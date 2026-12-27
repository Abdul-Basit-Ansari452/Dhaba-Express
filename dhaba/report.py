"""Turn all orders into one summary."""

import json
from collections import Counter
from collections.abc import Iterable

from dhaba.models import Order


def build_report(orders: Iterable[Order]) -> dict:
    by_status: Counter[str] = Counter()
    delivered_units: Counter[str] = Counter()
    order_count = 0
    revenue = 0

    for order in orders:
        order_count += 1
        by_status[order.status] += 1
        if order.status == "delivered":
            revenue += order.total
            delivered_units[order.dish] += order.quantity

    # C-103 still leaves ranking and tie semantics open; this counts delivered units.
    best_seller = delivered_units.most_common(1)[0][0] if delivered_units else None
    return {
        "orders": order_count,
        "by_status": dict(by_status),
        "revenue": revenue,
        "best_seller": best_seller,
    }


def save_report(report: dict, path: str = "report.json") -> None:
    with open(path, "w", encoding="utf-8") as file:
        json.dump(report, file)
