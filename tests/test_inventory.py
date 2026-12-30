import pytest
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.regression
def test_sort_products_low_to_high(driver, logout_after_test):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.sort_products_low_to_high()
    actual_prices = inventory_page.get_product_prices()
    expected_prices = sorted(actual_prices)

    assert actual_prices, "No product prices found"
    assert actual_prices == expected_prices, f"Expected: {expected_prices}, Actual: {actual_prices}"


@pytest.mark.regression
def test_sort_products_z_to_a(driver, logout_after_test):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.sort_products_z_to_a()
    actual_names = inventory_page.get_product_names()
    expected_names = sorted(actual_names, reverse=True)

    assert actual_names, "No product names found"
    assert actual_names == expected_names, f"Expected: {expected_names}, Actual: {actual_names}"




