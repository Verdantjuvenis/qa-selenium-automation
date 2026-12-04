import os
import pytest

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from Utils.logger import get_logger


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser: chrome or brave"
    )


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    options = Options()

    if os.getenv("CI") == "true":
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")
    else:
        options.add_argument("--start-maximized")

    if browser == "brave":
        options.binary_location = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
    elif browser != "chrome":
        raise ValueError(f"Unsupported browser: {browser}")

    driver = webdriver.Chrome(options=options)

    yield driver
    driver.quit()


@pytest.fixture
def base_url():
    return "https://www.saucedemo.com/"


@pytest.fixture
def logged_in_driver(driver, base_url):
    login_page = LoginPage(driver)
    login_page.login(
        "standard_user",
        "secret_sauce",
        base_url
    )

    inventory_page = InventoryPage(driver)
    inventory_page.wait_for_inventory_loaded()

    return driver


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver") or item.funcargs.get("logged_in_driver")

        if driver:
            os.makedirs("screenshots", exist_ok=True)
            screenshot_path = f"screenshots/{item.name}.png"
            driver.save_screenshot(screenshot_path)

            logger = get_logger()
            logger.info(f"Screenshot saved: {screenshot_path}")
            logger.info(f"Failure URL: {driver.current_url}")