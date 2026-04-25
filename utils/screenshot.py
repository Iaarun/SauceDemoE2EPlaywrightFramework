# File: `utils/screenshot.py`
from pathlib import Path
from datetime import datetime
from .logger import get_logger

logger = get_logger()

def take_screenshot(page, test_name):
    """
    Save a screenshot to project_root/screenshots and return the absolute path.
    Logs error and re-raises on failure.
    """
    screenshots_dir = Path(__file__).resolve().parents[1] / "screenshots"
    screenshots_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    file_path = screenshots_dir / f"{test_name}_{timestamp}.png"

    try:
        page.screenshot(path=str(file_path), full_page=True)
        logger.info("Saved screenshot: %s", file_path)
        return str(file_path.resolve())
    except Exception as exc:
        logger.exception("Failed to save screenshot for %s: %s", test_name, exc)
        raise