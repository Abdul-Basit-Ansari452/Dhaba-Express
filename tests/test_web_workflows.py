"""Approved browser workflows over the instructor domain modules."""

import json
import re
from unittest.mock import patch
from urllib.parse import urlparse

from fastapi.testclient import TestClient

from dhaba import config, kitchen, orders, services, web_auth
from dhaba.report import save_report as write_report
from dhaba.web import app


def csrf(html: str) -> str:
    match = re.search(r'name="csrf_token" value="([^"]+)"', html)
    assert match, "state-changing form has a CSRF token"
    return match.group(1)


def register(client: TestClient, username: str):
    token = csrf(client.get("/register").text)
    response = client.post(
        "/register",
        data={"username": username, "password": "chai-lover-99", "csrf_token": token},
        follow_redirects=False,
    )
    assert response.status_code == 303
    return response


def test_browser_routes_are_registered_and_documented(monkeypatch):
    monkeypatch.setattr(
        config, "WEB_SESSION_SECRET", "test-secret-for-local-integration"
    )
    with TestClient(app) as client:
        paths = client.get("/openapi.json").json()["paths"]
        for path in (
            "/register",
            "/login",
            "/logout",
            "/orders",
            "/kitchen",
            "/kitchen/process",
            "/report",
        ):
            assert path in paths
        assert {"get", "post"} <= set(paths["/register"])
        assert {"get", "post"} <= set(paths["/login"])
        assert {"get", "post"} <= set(paths["/orders"])
        assert {"get", "post"} <= set(paths["/report"])
        assert "post" in paths["/kitchen/process"]
        assert client.get("/").status_code == 200


def test_authenticated_navigation_links_resolve(monkeypatch):
    monkeypatch.setattr(
        config, "WEB_SESSION_SECRET", "test-secret-for-local-integration"
    )
    with TestClient(app) as client:
        register(client, "sara")
        for path in (
            "/",
            "/menu",
            "/register",
            "/login",
            "/orders",
            "/kitchen",
            "/report",
        ):
            page = client.get(path)
            assert page.status_code == 200
            for href in re.findall(r'href="([^"]+)"', page.text):
                if href.startswith("http://testserver"):
                    assert client.get(urlparse(href).path).status_code == 200


def test_registration_login_logout_and_csrf_boundaries(monkeypatch):
    monkeypatch.setattr(
        config, "WEB_SESSION_SECRET", "test-secret-for-local-integration"
    )
    with TestClient(app) as first, TestClient(app) as second:
        assert first.get("/orders", follow_redirects=False).status_code == 303
        assert (
            first.post(
                "/register", data={"username": "sara", "password": "12345678"}
            ).status_code
            == 403
        )
        register(first, "sara")
        assert first.get("/orders").status_code == 200
        assert second.get("/orders", follow_redirects=False).status_code == 303
        token = csrf(first.get("/orders").text)
        assert first.post("/logout", data={"csrf_token": "wrong"}).status_code == 403
        assert (
            first.post(
                "/logout", data={"csrf_token": token}, follow_redirects=False
            ).status_code
            == 303
        )
        assert first.get("/orders", follow_redirects=False).status_code == 303
        login_token = csrf(first.get("/login").text)
        bad = first.post(
            "/login",
            data={"username": "sara", "password": "wrong", "csrf_token": login_token},
        )
        assert bad.status_code == 400
        assert "Wrong username or password" in bad.text
        good = first.post(
            "/login",
            data={
                "username": "sara",
                "password": "chai-lover-99",
                "csrf_token": login_token,
            },
            follow_redirects=False,
        )
        assert good.status_code == 303
        assert first.get("/orders").status_code == 200


def test_tampered_and_expired_session_cannot_access_orders(monkeypatch):
    monkeypatch.setattr(
        config, "WEB_SESSION_SECRET", "test-secret-for-local-integration"
    )
    with TestClient(app) as client:
        registered = register(client, "sara")
        session = client.cookies.get(web_auth.SESSION_COOKIE)
        assert session
        cookie_header = registered.headers.get("set-cookie", "").lower()
        assert "httponly" in cookie_header
        assert "samesite=lax" in cookie_header
        client.cookies.delete(web_auth.SESSION_COOKIE)
        client.cookies.set(web_auth.SESSION_COOKIE, session + "tampered")
        assert client.get("/orders", follow_redirects=False).status_code == 303
        client.cookies.set(web_auth.SESSION_COOKIE, session)
        with patch.object(
            web_auth.time,
            "time",
            return_value=web_auth.time.time() + config.WEB_SESSION_MAX_AGE + 1,
        ):
            assert client.get("/orders", follow_redirects=False).status_code == 303


def test_order_persistence_ownership_and_validation(monkeypatch):
    monkeypatch.setattr(
        config, "WEB_SESSION_SECRET", "test-secret-for-local-integration"
    )
    with TestClient(app) as first, TestClient(app) as second:
        register(first, "sara")
        register(second, "ali")
        menu = first.get("/menu")
        token = csrf(menu.text)
        invalid = first.post(
            "/orders", data={"dish": "chai", "quantity": "21", "csrf_token": token}
        )
        assert invalid.status_code == 400
        assert "Quantity must be from 1 to 20" in invalid.text
        placed = first.post(
            "/orders",
            data={"dish": "chai", "quantity": "2", "csrf_token": token},
            follow_redirects=False,
        )
        assert placed.status_code == 303
        assert "Rs 160" in first.get("/orders").text
        assert "Rs 160" not in second.get("/orders").text
        assert (
            first.post(
                "/orders", data={"dish": "chai", "quantity": "1", "csrf_token": "wrong"}
            ).status_code
            == 403
        )
        assert len(orders.orders_of(_user("sara"))) == 1


def test_account_and_order_errors_keep_data_safe(monkeypatch):
    monkeypatch.setattr(
        config, "WEB_SESSION_SECRET", "test-secret-for-local-integration"
    )
    with TestClient(app) as first, TestClient(app) as second:
        register(first, "sara")
        token = csrf(second.get("/register").text)
        short = second.post(
            "/register",
            data={"username": "ali", "password": "short", "csrf_token": token},
        )
        duplicate = second.post(
            "/register",
            data={"username": "sara", "password": "chai-lover-99", "csrf_token": token},
        )
        assert short.status_code == duplicate.status_code == 400
        assert "Password must be at least 8 characters" in short.text
        assert "already taken" in duplicate.text
        menu_token = csrf(first.get("/menu").text)
        unknown = first.post(
            "/orders",
            data={"dish": "pizza", "quantity": "1", "csrf_token": menu_token},
        )
        nonnumeric = first.post(
            "/orders",
            data={"dish": "chai", "quantity": "many", "csrf_token": menu_token},
        )
        assert unknown.status_code == nonnumeric.status_code == 400
        assert "We do not sell pizza" in unknown.text
        assert "Quantity must be a number" in nonnumeric.text
        assert orders.orders_of(_user("sara")) == []
        assert first.post("/kitchen/process", data={}).status_code == 403
        assert first.post("/report", data={}).status_code == 403


def _user(name):
    from dhaba.accounts import login

    return login(name, "chai-lover-99")


def test_kitchen_and_report_show_real_results(monkeypatch, tmp_path):
    monkeypatch.setattr(
        config, "WEB_SESSION_SECRET", "test-secret-for-local-integration"
    )

    async def payment_succeeds(_order):
        return None

    async def fair_weather(_client):
        return 30

    with (
        patch.object(services, "call_payment_company", payment_succeeds),
        patch.object(kitchen, "delivery_minutes", fair_weather),
        patch(
            "dhaba.web.save_report",
            side_effect=lambda summary: write_report(
                summary, str(tmp_path / "report.json")
            ),
        ),
        TestClient(app) as client,
    ):
        assert client.get("/kitchen", follow_redirects=False).status_code == 303
        assert client.get("/report", follow_redirects=False).status_code == 303
        register(client, "sara")
        token = csrf(client.get("/menu").text)
        client.post(
            "/orders", data={"dish": "chai", "quantity": "2", "csrf_token": token}
        )
        kitchen_page = client.get("/kitchen")
        assert kitchen_page.status_code == 200
        processed = client.post(
            "/kitchen/process", data={"csrf_token": csrf(kitchen_page.text)}
        )
        assert processed.status_code == 200
        assert "delivered" in processed.text
        assert "30 minutes" in processed.text
        report_page = client.get("/report")
        assert report_page.status_code == 200
        report = client.post("/report", data={"csrf_token": csrf(report_page.text)})
        assert report.status_code == 200
        assert "160" in report.text
        assert "chai" in report.text.lower()
        assert json.loads((tmp_path / "report.json").read_text())["revenue"] == 160


def test_empty_authenticated_pages_show_factual_states(monkeypatch):
    monkeypatch.setattr(
        config, "WEB_SESSION_SECRET", "test-secret-for-local-integration"
    )

    async def fair_weather(_client):
        return 30

    with (
        patch.object(kitchen, "delivery_minutes", fair_weather),
        TestClient(app) as client,
    ):
        register(client, "sara")
        assert "No orders yet" in client.get("/orders").text
        kitchen_page = client.get("/kitchen")
        empty_kitchen = client.post(
            "/kitchen/process", data={"csrf_token": csrf(kitchen_page.text)}
        )
        assert empty_kitchen.status_code == 200
        assert "No waiting orders" in empty_kitchen.text
        report = client.get("/report")
        assert "No delivered sales yet" in report.text
        assert "Rs 0" in report.text


def test_unexpected_error_returns_safe_html(monkeypatch):
    monkeypatch.setattr(
        config, "WEB_SESSION_SECRET", "test-secret-for-local-integration"
    )
    with (
        patch(
            "dhaba.web.get_menu", side_effect=RuntimeError("private-upstream-detail")
        ),
        TestClient(app, raise_server_exceptions=False) as client,
    ):
        response = client.get("/menu", headers={"accept": "text/html"})
    assert response.status_code == 500
    assert "Something went wrong" in response.text
    assert "private-upstream-detail" not in response.text


def test_stored_username_is_escaped_in_orders_page(monkeypatch):
    monkeypatch.setattr(
        config, "WEB_SESSION_SECRET", "test-secret-for-local-integration"
    )
    name = "<script>alert(1)</script>"
    with TestClient(app) as client:
        register(client, name)
        page = client.get("/orders")
    assert page.status_code == 200
    assert name not in page.text
    assert "&lt;script&gt;" in page.text
