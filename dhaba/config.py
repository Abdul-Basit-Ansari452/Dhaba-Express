"""All settings in one place. Values come from .env."""

import os

from dotenv import load_dotenv

load_dotenv()

DB_PATH: str = os.getenv("DB_PATH", "dhaba.db")
LOG_FILE: str = os.getenv("LOG_FILE", "dhaba.log")
WEATHER_URL: str = os.getenv("WEATHER_URL", "https://api.open-meteo.com/v1/forecast")
STOVES: int = int(os.getenv("STOVES", "2"))
PAYMENT_TIMEOUT: float = float(os.getenv("PAYMENT_TIMEOUT", "2"))
WEB_SESSION_SECRET: str = os.getenv("WEB_SESSION_SECRET", "")
WEB_SESSION_MAX_AGE: int = int(os.getenv("WEB_SESSION_MAX_AGE", "3600"))
WEB_SECURE_COOKIES: bool = os.getenv("WEB_SECURE_COOKIES", "false").lower() == "true"
