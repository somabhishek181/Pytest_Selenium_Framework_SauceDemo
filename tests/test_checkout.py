import logging
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage    
from pathlib import Path
import time
from utilities.pdf_reader import get_receipt_details
from decimal import Decimal
import pytest

logger = logging.getLogger(__name__)

@pytest.mark.smoke
@pytest.mark.regression
def test_complete_checkout_process(driver, logout_after_test):
    login_page = LoginPage(driver)
    login_page.open_login_page()

    login_page.login("standard_user", "secret_sauce")
    WebDriverWait(driver, 10).until(EC.url_contains("inventory.html"))
    
    inventory_page = InventoryPage(driver)
    actual_title = inventory_page.get_page_title()
    assert actual_title == "Swag Labs", (f"Expected: Products, Actual: {actual_title}")
    logger.info("PASS: Inventory page title verified successfully")
    #assert inventory_page.get_page_title() == "Swag Labs"

    inventory_page.add_backpack_to_cart()
    actual_count = inventory_page.get_cart_count()
    assert actual_count == "1", (f"Expected cart count: 1, Actual: {actual_count}")

    logger.info("PASS: Cart count verified successfully")

    #assert inventory_page.get_cart_count() == "1"

    inventory_page.click_cart_icon()

    cart_page = CartPage(driver)
    actual_product = cart_page.get_product_name()

    assert actual_product == "Sauce Labs Backpack", (f"Expected: Sauce Labs Backpack, Actual: {actual_product}")

    logger.info("PASS: Product name verified successfully")
    #assert (cart_page.get_product_name() == "Sauce Labs Backpack")

    cart_page.click_checkout_button()

    checkout_page = CheckoutPage(driver)
    checkout_page.enter_user_details("John", "Doe", "12345")
    checkout_page.click_continue_button()

    WebDriverWait(driver, 10).until(EC.url_contains("checkout-step-two.html"))
    
    checkout_products = checkout_page.get_checkout_items()
    assert checkout_products, "No products found in checkout"
    logger.info("Checkout products: %s", checkout_products)

    checkout_page.click_finish_button()
    confirmation = checkout_page.get_confirmation_msg()
    assert confirmation == "Thank you for your order!"

    logger.info("PASS: Checkout completed successfully")
    #assert confirmation == "Thank you for your order!"

    # Step 1: Generate PDF receipt
    checkout_page.click_pdf_generation_button()

    # Step 2: Locate downloaded PDF
    #pdf_path = Path("downloads/order_receipt.pdf")

    #Locate dynamically generated PDF
    time.sleep(10)
    download_dir = Path("downloads")

    pdf_files = list(download_dir.glob("swag-labs-order-*.pdf"))

    assert pdf_files, "No Swag Labs receipt PDF found"

    # Select latest downloaded PDF
    pdf_path = max(pdf_files,
        key=lambda file: file.stat().st_mtime
    )

    logger.info("PDF found: %s", pdf_path)

    # Step 3: Verify PDF exists
    assert pdf_path.exists(), "Receipt PDF not downloaded"

    # Step 4: Extract receipt products
    receipt_products = get_receipt_details(pdf_path)

    assert receipt_products, "No products found in PDF receipt"

    # Normalize checkout products
    normalized_checkout_products = [
        {
            "name": item["name"].strip(),
            "price": Decimal(
                item["price"].replace("$", "").strip()
            )
        }
        for item in checkout_products
    ]

    # Step 5: Compare checkout and receipt products
    assert sorted(
        normalized_checkout_products,
        key=lambda item: (item["name"], item["price"])) == sorted(
        receipt_products,
        key=lambda item: (item["name"], item["price"])), (f"Checkout products: {normalized_checkout_products}\n"f"Receipt products: {receipt_products}")

    logger.info("PASS: Checkout products match PDF receipt products")