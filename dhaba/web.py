"""FastAPI HTML delivery layer over the instructor's domain functions."""

import asyncio
import logging
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import APIRouter, FastAPI, Form, Request
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from dhaba import accounts, config, kitchen, orders
from dhaba.database import create_tables
from dhaba.errors import BadOrder, DhabaError, LoginFailed
from dhaba.logs import setup_logging
from dhaba.models import User
from dhaba.orders import get_menu
from dhaba.report import build_report, save_report
from dhaba.web_auth import (
    CSRF_COOKIE,
    clear_session,
    form_token,
    identity,
    set_session,
    verify_form,
)

ROOT = Path(__file__).resolve().parent.parent
templates = Jinja2Templates(directory=ROOT / "templates")
public = APIRouter()
MENU_PHOTOS = frozenset({"chai", "naan", "karahi", "biryani"})
logger = logging.getLogger(__name__)


async def render(
    request: Request,
    name: str,
    data: dict | None = None,
    status_code: int = 200,
):
    user, session_csrf = await asyncio.to_thread(identity, request)
    context = dict(data or {})
    context["current_user"] = user
    if user is not None or name in {"register.html", "login.html"}:
        token, signed = form_token(request, session_csrf)
        context["csrf_token"] = token
    else:
        signed = None
    response = templates.TemplateResponse(
        request, name, context, status_code=status_code
    )
    if signed is not None:
        response.set_cookie(
            CSRF_COOKIE,
            signed,
            max_age=config.WEB_SESSION_MAX_AGE,
            httponly=True,
            samesite="lax",
            secure=config.WEB_SECURE_COOKIES or request.url.scheme == "https",
        )
    return response


async def signed_in(request: Request) -> tuple[User | None, str | None]:
    return await asyncio.to_thread(identity, request)


def login_redirect() -> RedirectResponse:
    return RedirectResponse("/login", status_code=303)


@asynccontextmanager
async def lifespan(_app: FastAPI):
    setup_logging()
    await asyncio.to_thread(create_tables)
    yield


@public.get("/", response_class=HTMLResponse)
async def home(request: Request):
    dishes = await asyncio.to_thread(get_menu)
    context = {"dishes": list(dishes.values())[:4], "menu_photos": MENU_PHOTOS}
    return await render(request, "home.html", context)


@public.get("/menu", response_class=HTMLResponse)
async def menu(request: Request):
    dishes = await asyncio.to_thread(get_menu)
    return await render(
        request, "menu.html", {"dishes": dishes.values(), "menu_photos": MENU_PHOTOS}
    )


@public.get("/register", response_class=HTMLResponse)
async def register_page(request: Request):
    return await render(request, "register.html")


@public.post("/register", response_class=HTMLResponse)
async def register(
    request: Request,
    username: str = Form(""),
    password: str = Form(""),
    csrf_token: str = Form(""),
):
    _, session_csrf = await signed_in(request)
    verify_form(request, csrf_token, session_csrf)
    if not username.strip():
        return await render(
            request, "register.html", {"error": "Username is required"}, 400
        )
    try:
        user = await asyncio.to_thread(accounts.register, username, password)
    except DhabaError as error:
        return await render(
            request, "register.html", {"error": str(error), "username": username}, 400
        )
    response = RedirectResponse("/orders", status_code=303)
    set_session(request, response, user)
    return response


@public.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return await render(request, "login.html")


@public.post("/login", response_class=HTMLResponse)
async def login(
    request: Request,
    username: str = Form(""),
    password: str = Form(""),
    csrf_token: str = Form(""),
):
    _, session_csrf = await signed_in(request)
    verify_form(request, csrf_token, session_csrf)
    try:
        user = await asyncio.to_thread(accounts.login, username, password)
    except LoginFailed as error:
        return await render(
            request, "login.html", {"error": str(error), "username": username}, 400
        )
    response = RedirectResponse("/orders", status_code=303)
    set_session(request, response, user)
    return response


@public.post("/logout", response_class=HTMLResponse)
async def logout(request: Request, csrf_token: str = Form("")):
    user, session_csrf = await signed_in(request)
    if user is None:
        return login_redirect()
    verify_form(request, csrf_token, session_csrf)
    response = RedirectResponse("/", status_code=303)
    clear_session(response)
    return response


@public.get("/orders", response_class=HTMLResponse)
async def own_orders(request: Request):
    user, _ = await signed_in(request)
    if user is None:
        return login_redirect()
    mine = await asyncio.to_thread(orders.orders_of, user)
    return await render(request, "orders.html", {"orders": mine})


@public.post("/orders", response_class=HTMLResponse)
async def place_order(
    request: Request,
    dish: str = Form(""),
    quantity: str = Form("1"),
    csrf_token: str = Form(""),
):
    user, session_csrf = await signed_in(request)
    if user is None:
        return login_redirect()
    verify_form(request, csrf_token, session_csrf)
    try:
        count = int(quantity)
    except ValueError:
        error = "Quantity must be a number"
    else:
        try:
            await asyncio.to_thread(orders.place_order, user, dish, count)
        except BadOrder as issue:
            error = str(issue)
        else:
            return RedirectResponse("/orders", status_code=303)
    dishes = await asyncio.to_thread(get_menu)
    return await render(
        request,
        "menu.html",
        {
            "dishes": dishes.values(),
            "menu_photos": MENU_PHOTOS,
            "error": error,
            "selected_dish": dish,
        },
        400,
    )


@public.get("/kitchen", response_class=HTMLResponse)
async def kitchen_page(request: Request):
    user, _ = await signed_in(request)
    if user is None:
        return login_redirect()
    return await render(request, "kitchen.html")


@public.post("/kitchen/process", response_class=HTMLResponse)
async def process_kitchen(request: Request, csrf_token: str = Form("")):
    user, session_csrf = await signed_in(request)
    if user is None:
        return login_redirect()
    verify_form(request, csrf_token, session_csrf)
    completed, minutes = await asyncio.to_thread(
        lambda: asyncio.run(kitchen.process_all())
    )
    return await render(
        request,
        "kitchen.html",
        {
            "completed": completed,
            "minutes": minutes,
            "processed": True,
        },
    )


@public.get("/report", response_class=HTMLResponse)
async def report_page(request: Request):
    user, _ = await signed_in(request)
    if user is None:
        return login_redirect()
    summary = await asyncio.to_thread(build_report, orders.all_orders())
    return await render(request, "report.html", {"summary": summary})


@public.post("/report", response_class=HTMLResponse)
async def generate_report(request: Request, csrf_token: str = Form("")):
    user, session_csrf = await signed_in(request)
    if user is None:
        return login_redirect()
    verify_form(request, csrf_token, session_csrf)
    summary = await asyncio.to_thread(build_report, orders.all_orders())
    await asyncio.to_thread(save_report, summary)
    return await render(request, "report.html", {"summary": summary, "saved": True})


app = FastAPI(title="Dhaba Express", lifespan=lifespan)
app.include_router(public)
app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")


@app.exception_handler(404)
async def not_found(request: Request, _exc: Exception):
    if "text/html" in request.headers.get("accept", ""):
        return await render(request, "not_found.html", status_code=404)
    return JSONResponse({"detail": "Not Found"}, status_code=404)


@app.exception_handler(Exception)
async def unexpected_error(request: Request, _exc: Exception):
    logger.exception("Unhandled web request failure")
    if "text/html" in request.headers.get("accept", ""):
        return await render(request, "error.html", status_code=500)
    return JSONResponse({"detail": "Something went wrong"}, status_code=500)
