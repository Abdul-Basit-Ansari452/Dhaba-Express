"""Additional checks for requirements not fully covered by milestones."""

import asyncio
import inspect
import io
import logging
import unittest
from logging.handlers import RotatingFileHandler
from pathlib import Path
from unittest.mock import patch
from uuid import uuid4

from dhaba import accounts, config, kitchen, orders, services
from dhaba import app as cli_app
from dhaba.database import connect, create_tables
from dhaba.decorators import async_timer
from dhaba.errors import BadOrder
from dhaba.models import Order
from dhaba.report import build_report


class DomainReviewTests(unittest.TestCase):
    def setUp(self):
        self.scratch = Path(__file__).resolve().parent.parent / ".review-tmp"
        self.scratch.mkdir(exist_ok=True)
        self.database = self.scratch / f"review-{uuid4().hex}.db"
        self.addCleanup(self.database.unlink, missing_ok=True)
        database_patch = patch.object(config, "DB_PATH", str(self.database))
        database_patch.start()
        self.addCleanup(database_patch.stop)
        create_tables()

    def test_menu_seed_is_idempotent_and_reads_persisted_dishes(self):
        create_tables()
        with connect() as db:
            self.assertEqual(db.execute("SELECT COUNT(*) FROM menu").fetchone()[0], 4)
            db.execute("INSERT INTO menu VALUES (?, ?, ?)", ("test dish", 250, 0.1))
        self.assertEqual(orders.get_menu()["test dish"].price, 250)

    def test_order_boundaries_status_filter_and_stream(self):
        user = accounts.register("sara", "chai-lover-99")
        first = orders.place_order(user, "chai", 1)
        last = orders.place_order(user, "chai", 20)
        self.assertEqual((first.total, last.total), (80, 1600))
        for quantity in (0, 21):
            with self.assertRaises(BadOrder):
                orders.place_order(user, "chai", quantity)
        orders.set_status(first, "paid")
        self.assertEqual(
            [item.id for item in orders.orders_with_status("paid")], [first.id]
        )
        self.assertEqual(
            [item.id for item in orders.orders_with_status("placed")], [last.id]
        )
        stream = orders.all_orders()
        self.assertTrue(inspect.isgenerator(stream))
        self.assertEqual([item.id for item in stream], [first.id, last.id])

    def test_async_timer_logs_even_if_wrapped_operation_fails(self):
        @async_timer
        async def broken_operation():
            raise RuntimeError("expected")

        with (
            self.assertLogs("dhaba.decorators", level="INFO") as captured,
            self.assertRaisesRegex(RuntimeError, "expected"),
        ):
            asyncio.run(broken_operation())
        self.assertIn("broken_operation took", captured.output[0])

    def test_order_workflow_preserves_database_integrity_and_user_scope(self):
        sara = accounts.register("sara", "chai-lover-99")
        ali = accounts.register("ali", "naan-lover-99")
        placed = orders.place_order(sara, "chai", 2)
        orders.place_order(ali, "naan")

        async def payment_succeeds(_order):
            return None

        async def fair_weather(_client):
            return 30

        with (
            patch.object(services, "call_payment_company", payment_succeeds),
            patch.object(kitchen, "delivery_minutes", fair_weather),
        ):
            completed, minutes = asyncio.run(kitchen.process_all())

        self.assertEqual(minutes, 30)
        self.assertEqual([order.status for order in completed], ["delivered"] * 2)
        self.assertEqual([order.id for order in orders.orders_of(sara)], [placed.id])
        self.assertEqual(orders.orders_of(sara)[0].total, 160)
        with connect() as db:
            self.assertEqual(db.execute("PRAGMA integrity_check").fetchone()[0], "ok")
            self.assertEqual(db.execute("SELECT COUNT(*) FROM orders").fetchone()[0], 2)

    def test_kitchen_persists_each_successful_status_transition(self):
        user = accounts.register("sara", "chai-lover-99")
        placed = orders.place_order(user, "chai")
        dish = orders.get_menu()["chai"]
        observed = []
        real_set_status = kitchen.set_status

        async def payment_succeeds(_order):
            return None

        def record_status(order, status):
            real_set_status(order, status)
            with connect() as db:
                observed.append(
                    db.execute(
                        "SELECT status FROM orders WHERE id = ?", (order.id,)
                    ).fetchone()[0]
                )

        with (
            patch.object(kitchen, "take_payment", payment_succeeds),
            patch.object(kitchen, "set_status", record_status),
        ):
            asyncio.run(kitchen.process_order(placed, dish, asyncio.Semaphore(1)))

        self.assertEqual(observed, ["paid", "cooked", "delivered"])
        self.assertEqual(orders.orders_of(user)[0].status, "delivered")

    def test_file_logging_works_when_a_handler_already_exists(self):
        log_path = self.scratch / f"review-{uuid4().hex}.log"
        self.addCleanup(log_path.unlink, missing_ok=True)
        root = logging.getLogger()
        old_handlers = root.handlers[:]
        old_level = root.level
        root.addHandler(logging.StreamHandler())
        try:
            with patch.object(config, "LOG_FILE", str(log_path)):
                from dhaba.logs import setup_logging

                setup_logging()
                root.setLevel(logging.ERROR)
                setup_logging()
                logging.getLogger("dhaba.review").warning("review marker")
                logging.getLogger("dhaba.review").info("info marker")
                accounts.register("loguser", "keep-secret-123")
            self.assertTrue(log_path.exists())
            saved = log_path.read_text(encoding="utf-8")
            self.assertIn("review marker", saved)
            self.assertIn("info marker", saved)
            self.assertNotIn("keep-secret-123", saved)
            self.assertEqual(
                sum(handler.name == "dhaba-file" for handler in root.handlers), 1
            )
        finally:
            for handler in root.handlers[:]:
                if handler not in old_handlers:
                    root.removeHandler(handler)
                    if isinstance(handler, RotatingFileHandler):
                        handler.close()
            root.setLevel(old_level)

    def test_report_counts_delivered_money_and_all_statuses(self):
        sara = accounts.register("sara", "chai-lover-99")
        delivered = orders.place_order(sara, "chai", 2)
        failed = orders.place_order(sara, "karahi")
        orders.set_status(delivered, "delivered")
        orders.set_status(failed, "failed")
        report = build_report(orders.all_orders())
        self.assertEqual(report["orders"], 2)
        self.assertEqual(report["by_status"], {"delivered": 1, "failed": 1})
        self.assertEqual(report["revenue"], 160)
        self.assertEqual(report["best_seller"], "chai")

    def test_report_excludes_every_non_delivered_status_from_sales(self):
        statuses = (
            "placed",
            "paid",
            "cooked",
            "failed",
            "pending",
            "preparing",
            "cancelled",
        )
        rows = [
            Order(index, 1, "karahi", 1, 1200, status)
            for index, status in enumerate(statuses, 1)
        ]
        rows.append(Order(8, 1, "chai", 2, 160, "delivered"))

        result = build_report(iter(rows))

        self.assertEqual(result["orders"], 8)
        self.assertEqual(
            result["by_status"], {status: 1 for status in (*statuses, "delivered")}
        )
        self.assertEqual(result["revenue"], 160)
        self.assertEqual(result["best_seller"], "chai")

    def test_empty_report_has_expected_shape(self):
        self.assertEqual(
            build_report(iter(())),
            {"orders": 0, "by_status": {}, "revenue": 0, "best_seller": None},
        )

    def test_weather_failure_log_omits_exception_details(self):
        class BrokenClient:
            async def get(self, *_args, **_kwargs):
                raise RuntimeError("token=private-value")

        output = io.StringIO()
        handler = logging.StreamHandler(output)
        logger = logging.getLogger("dhaba.services")
        logger.addHandler(handler)
        try:
            self.assertEqual(asyncio.run(services.delivery_minutes(BrokenClient())), 30)
            self.assertIn("Weather unavailable", output.getvalue())
            self.assertNotIn("private-value", output.getvalue())
        finally:
            logger.removeHandler(handler)
            handler.close()

    def test_zero_stoves_fails_fast(self):
        user = accounts.register("sara", "chai-lover-99")
        orders.place_order(user, "chai")

        async def payment_succeeds(_order):
            return None

        async def fair_weather(_client):
            return 30

        with (
            patch.object(config, "STOVES", 0),
            patch.object(services, "call_payment_company", payment_succeeds),
            patch.object(kitchen, "delivery_minutes", fair_weather),
            self.assertRaisesRegex(ValueError, "STOVES"),
        ):
            asyncio.run(asyncio.wait_for(kitchen.process_all(), 0.2))

    def test_cli_rejects_bad_order_input_without_persisting(self):
        session = cli_app.Session()
        self.assertIn("log in", asyncio.run(cli_app.handle(session, "order chai 2")))
        session.user = accounts.register("sara", "chai-lover-99")
        for command in ("order pizza", "order chai 0", "order chai many"):
            self.assertIn("Sorry:", asyncio.run(cli_app.handle(session, command)))
        self.assertEqual(orders.orders_of(session.user), [])

    def test_cli_full_order_and_report_workflow(self):
        async def payment_succeeds(_order):
            return None

        async def fair_weather(_client):
            return 30

        async def exercise_commands():
            session = cli_app.Session()
            for command in ("order chai 2", "my-orders", "cook", "report"):
                self.assertIn("log in", await cli_app.handle(session, command))
            self.assertEqual(
                await cli_app.handle(session, "register sara"), "Welcome, sara!"
            )
            self.assertIn("chai", await cli_app.handle(session, "menu"))
            self.assertIn("Rs 160", await cli_app.handle(session, "order chai 2"))
            self.assertIn("placed", await cli_app.handle(session, "my-orders"))
            self.assertIn("delivered", await cli_app.handle(session, "cook"))
            self.assertIn("delivered", await cli_app.handle(session, "my-orders"))
            self.assertIn("revenue: 160", await cli_app.handle(session, "report"))

        with (
            patch.object(cli_app, "getpass", return_value="chai-lover-99"),
            patch.object(services, "call_payment_company", payment_succeeds),
            patch.object(kitchen, "delivery_minutes", fair_weather),
            patch.object(cli_app, "save_report") as save_report,
        ):
            asyncio.run(exercise_commands())
        save_report.assert_called_once()
        self.assertEqual(save_report.call_args.args[0]["revenue"], 160)


if __name__ == "__main__":
    unittest.main()
