import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage


@pytest.mark.smoke
@pytest.mark.regression
def test_valid_login(driver, logout_after_test):
    login_page = LoginPage(driver)
    login_page.open_login_page()

    login_page.login("standard_user", "secret_sauce")
    WebDriverWait(driver, 10).until(EC.url_contains("inventory.html"))

    assert "inventory.html" in driver.current_url

@pytest.mark.regression
def test_invalid_login(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login("invalid_user", "invalid_password")
    error_message = login_page.get_error_message()
    assert "Username and password do not match" in error_message