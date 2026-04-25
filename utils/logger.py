# python
# File: `utils/logger.py`
from pathlib import Path
import logging
import sys

def get_logger():
    """
    Return a configured logger named 'playwright_framework'.
    Ensures logs live in project_root/logs and prevents propagation to ancestor loggers.
    Always adds a file handler for `logs/test.log` and a console handler if they're missing.
    """
    logger = logging.getLogger("playwright_framework")

    # Ensure logger level and prevent double-propagation
    logger.setLevel(logging.INFO)
    logger.propagate = False

    logs_dir = Path(__file__).resolve().parents[1] / "logs"
    logs_dir.mkdir(parents=True, exist_ok=True)
    log_path = (logs_dir / "test.log").resolve()

    has_file_for_path = False
    has_console = False

    for h in logger.handlers:
        # Safely check file handler filename
        base = getattr(h, "baseFilename", None)
        if base:
            try:
                existing = Path(base).resolve()
                if existing == log_path:
                    has_file_for_path = True
            except Exception:
                pass

        # Detect console handlers: stream handlers that are not file handlers
        if isinstance(h, logging.StreamHandler) and not isinstance(h, logging.FileHandler):
            # If handler exposes a stream, ensure it's stdout/stderr to count as console
            stream = getattr(h, "stream", None)
            if stream in (sys.stdout, sys.stderr) or stream is None:
                has_console = True

    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")

    if not has_file_for_path:
        file_handler = logging.FileHandler(str(log_path), mode="a", encoding="utf-8")
        file_handler.setFormatter(formatter)
        file_handler.setLevel(logging.INFO)
        logger.addHandler(file_handler)

    if not has_console:
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        console_handler.setLevel(logging.INFO)
        logger.addHandler(console_handler)

    return logger

# Module-level convenience logger
logger = get_logger()