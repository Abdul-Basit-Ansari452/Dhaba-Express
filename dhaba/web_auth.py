"""Per-browser signed identity and form CSRF tokens for the HTML delivery layer."""

import base64
import binascii
import hashlib
import hmac
import json
import secrets
import time

from fastapi import HTTPException, Request, Response

from dhaba import config
from dhaba.database import connect
from dhaba.models import User

SESSION_COOKIE = "dhaba_session"
CSRF_COOKIE = "dhaba_form"


def _secret() -> bytes:
    secret = config.WEB_SESSION_SECRET
    if len(secret) < 32:
        raise RuntimeError("WEB_SESSION_SECRET must be at least 32 characters")
    return secret.encode("utf-8")


def _encode(purpose: str, data: dict) -> str:
    body = base64.urlsafe_b64encode(
        json.dumps(data, separators=(",", ":")).encode("utf-8")
    ).rstrip(b"=")
    signature = hmac.new(
        _secret(), purpose.encode() + b"." + body, hashlib.sha256
    ).digest()
    return (
        body.decode("ascii")
        + "."
        + base64.urlsafe_b64encode(signature).rstrip(b"=").decode("ascii")
    )


def _decode(purpose: str, token: str | None) -> dict | None:
    if not token:
        return None
    try:
        body, signature = token.split(".", 1)
        expected = hmac.new(
            _secret(), purpose.encode() + b"." + body.encode("ascii"), hashlib.sha256
        ).digest()
        actual = base64.urlsafe_b64decode(signature + "=" * (-len(signature) % 4))
        if not hmac.compare_digest(expected, actual):
            return None
        data = json.loads(base64.urlsafe_b64decode(body + "=" * (-len(body) % 4)))
        if not isinstance(data, dict) or type(data.get("exp")) is not int:
            return None
        if data["exp"] <= int(time.time()):
            return None
        return data
    except (ValueError, UnicodeError, binascii.Error):
        return None


def identity(request: Request) -> tuple[User | None, str | None]:
    data = _decode("session", request.cookies.get(SESSION_COOKIE))
    if (
        data is None
        or type(data.get("uid")) is not int
        or not isinstance(data.get("csrf"), str)
    ):
        return None, None
    with connect() as db:
        row = db.execute(
            "SELECT id, username FROM users WHERE id = ?", (data["uid"],)
        ).fetchone()
    if row is None:
        return None, None
    return User(row["id"], row["username"]), data["csrf"]


def form_token(request: Request, session_csrf: str | None) -> tuple[str, str | None]:
    if session_csrf is not None:
        return session_csrf, None
    data = _decode("form", request.cookies.get(CSRF_COOKIE))
    if data and isinstance(data.get("csrf"), str):
        return data["csrf"], None
    token = secrets.token_urlsafe(32)
    signed = _encode(
        "form", {"csrf": token, "exp": int(time.time()) + config.WEB_SESSION_MAX_AGE}
    )
    return token, signed


def verify_form(request: Request, submitted: str, session_csrf: str | None) -> None:
    if session_csrf is None:
        data = _decode("form", request.cookies.get(CSRF_COOKIE))
        expected = data.get("csrf") if data else None
    else:
        expected = session_csrf
    if (
        not isinstance(expected, str)
        or not submitted
        or not hmac.compare_digest(expected, submitted)
    ):
        raise HTTPException(status_code=403, detail="Invalid form token")


def set_session(request: Request, response: Response, user: User) -> None:
    token = _encode(
        "session",
        {
            "uid": user.id,
            "csrf": secrets.token_urlsafe(32),
            "exp": int(time.time()) + config.WEB_SESSION_MAX_AGE,
        },
    )
    response.set_cookie(
        SESSION_COOKIE,
        token,
        max_age=config.WEB_SESSION_MAX_AGE,
        httponly=True,
        samesite="lax",
        secure=config.WEB_SECURE_COOKIES or request.url.scheme == "https",
    )
    response.delete_cookie(CSRF_COOKIE)


def clear_session(response: Response) -> None:
    response.delete_cookie(SESSION_COOKIE)
