import pytest
from playwright.sync_api import sync_playwright
from utils.logger import get_logger
from utils.screenshot import take_screenshot

logger = get_logger()


@pytest.fixture(autouse=True)
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        yield page
        browser.close()


# 🔥 Hook: runs after each test
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page = item.funcargs.get("page", None)

        if page:
            test_name = item.name
            screenshot_path = take_screenshot(page, test_name)

            logger.error(f"Test Failed: {test_name}")
            logger.error(f"Screenshot saved at: {screenshot_path}")