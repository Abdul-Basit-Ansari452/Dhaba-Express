"""Public web delivery checks; independent of browser session decisions."""

from unittest.mock import patch

from fastapi.testclient import TestClient

from dhaba.models import Dish
from dhaba.web import app


def test_home_and_menu_show_real_dishes():
    with TestClient(app) as client:
        home = client.get("/")
        menu = client.get("/menu")
    assert home.status_code == 200
    assert "Dhaba Express" in home.text
    assert 'id="main" tabindex="-1"' in home.text
    assert 'href="#main"' in home.text
    assert "Rs 1200" in home.text
    assert menu.status_code == 200
    for dish, price in [("chai", 80), ("naan", 40), ("karahi", 1200), ("biryani", 350)]:
        assert dish in menu.text
        assert f"Rs {price}" in menu.text


def test_openapi_and_local_static_mount():
    with TestClient(app) as client:
        schema = client.get("/openapi.json")
        stylesheet = client.get("/static/site.css")
    assert schema.status_code == 200
    assert "/menu" in schema.json()["paths"]
    assert stylesheet.status_code == 200


def test_menu_photos_are_local_and_navigation_is_functional():
    with TestClient(app) as client:
        menu = client.get("/menu")
        script = client.get("/static/site.js")
        icon = client.get("/static/icons/menu.svg")
        image_paths = [
            f"/static/images/dish-{name}{size}.webp"
            for name in ("chai", "naan", "karahi", "biryani")
            for size in ("", "-small")
        ]
        image_paths.extend(
            (
                "/static/images/hero-dhaba-table.webp",
                "/static/images/hero-dhaba-table-small.webp",
            )
        )
        images = [client.get(path) for path in image_paths]
        home = client.get("/")
    assert 'aria-current="page"' in menu.text
    assert "<h2>Chai</h2>" in menu.text
    assert "<h3>Chai</h3>" not in menu.text
    assert 'href="http://testserver/menu"' in home.text
    assert script.status_code == 200
    assert icon.status_code == 200
    assert icon.headers["content-type"] == "image/svg+xml"
    assert all(
        response.status_code == 200 and response.headers["content-type"] == "image/webp"
        for response in images
    )


def test_empty_menu_and_html_not_found_state():
    with patch("dhaba.web.get_menu", return_value={}), TestClient(app) as client:
        home = client.get("/")
        menu = client.get("/menu")
    assert "The menu is currently empty" in home.text
    assert "The menu is currently empty" in menu.text
    with TestClient(app) as client:
        missing = client.get("/missing-page", headers={"accept": "text/html"})
        missing_json = client.get(
            "/missing-page", headers={"accept": "application/json"}
        )
    assert missing.status_code == 404
    assert "We couldn’t find that page" in missing.text
    assert "Go to home" in missing.text
    assert missing_json.status_code == 404
    assert missing_json.json() == {"detail": "Not Found"}


def test_menu_escapes_stored_dish_name():
    name = "<script>alert(1)</script>"
    with (
        patch("dhaba.web.get_menu", return_value={name: Dish(name, 100, 1)}),
        TestClient(app) as client,
    ):
        response = client.get("/menu")
    assert response.status_code == 200
    assert "<script>alert(1)</script>" not in response.text
    assert "&lt;script&gt;" in response.text
