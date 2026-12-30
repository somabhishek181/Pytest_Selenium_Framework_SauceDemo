import pytest
from pathlib import Path
import base64
import logging
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from pages.inventory_page import InventoryPage


logger = logging.getLogger(__name__)

@pytest.fixture(scope="function")
def driver():
    download_dir = (Path.cwd() / "downloads").resolve()
    download_dir.mkdir(parents=True, exist_ok=True)
    
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--window-size=1920,1080")
    prefs = {
        "download.default_directory": str(download_dir),
        "download.prompt_for_download": False,
        "plugins.always_open_pdf_externally": True,
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    }
    chrome_options.add_experimental_option("prefs", prefs)
    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()

    yield driver
    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield

    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs.get("driver")

        if driver is not None:

            screenshot_dir = Path(
                "reports/screenshots"
            )

            screenshot_dir.mkdir(
                parents=True,
                exist_ok=True
            )

            timestamp = datetime.now().strftime(
                "%Y%m%d_%H%M%S_%f"
            )

            screenshot_path = (
                screenshot_dir /
                f"{item.name}_{timestamp}.png"
            )

            driver.save_screenshot(
                str(screenshot_path)
            )

            print(
                f"Screenshot captured: {screenshot_path}"
            )

            html_plugin = item.config.pluginmanager.getplugin(
                "html"
            )

            if html_plugin is not None:

                from pytest_html import extras

                screenshot_bytes = driver.get_screenshot_as_png()

                extra = getattr(
                    report,
                    "extras",
                    []
                )

                screenshot_base64 = base64.b64encode(screenshot_bytes).decode("utf-8")

                extra.append(
                extras.png(
                    screenshot_base64,
                    name="Failure Screenshot"
                )
            )

                report.extras = extra


@pytest.fixture
def logout_after_test(driver):
    yield
    # if "/inventory.html" in driver.current_url:
    #     InventoryPage(driver).logout()
    try:
        inventory_page = InventoryPage(driver)

        if inventory_page.is_logout_available():

            inventory_page.logout()

            WebDriverWait(driver, 10).until(
                EC.visibility_of_element_located(
                    (By.ID, "login-button")
                )
            )

            logger.info(
                "PASS: Logout completed successfully"
            )

        else:
            logger.info(
                "Logout skipped: User not logged in"
            )

    except Exception:
        logger.exception(
            "Logout failed during teardown"
        )