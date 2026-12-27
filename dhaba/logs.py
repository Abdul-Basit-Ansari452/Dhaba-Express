"""Send logs to a file, so they do not mix with the program's own output."""

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

from dhaba import config


def setup_logging() -> None:
    root = logging.getLogger()
    log_path = str(Path(config.LOG_FILE).resolve())
    active_handler = None
    for existing in root.handlers[:]:
        if isinstance(existing, RotatingFileHandler) and existing.name == "dhaba-file":
            if existing.baseFilename == log_path and active_handler is None:
                active_handler = existing
            else:
                root.removeHandler(existing)
                existing.close()

    if active_handler is None:
        handler = RotatingFileHandler(
            log_path, maxBytes=500_000, backupCount=3, encoding="utf-8"
        )
        handler.name = "dhaba-file"
        handler.setFormatter(
            logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s")
        )
        root.addHandler(handler)
    if root.level > logging.INFO:
        root.setLevel(logging.INFO)
    logging.getLogger("httpx2").setLevel(logging.WARNING)
