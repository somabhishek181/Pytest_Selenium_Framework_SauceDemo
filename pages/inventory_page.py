from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC

class InventoryPage(BasePage):
    PAGE_TITLE = "Swag Labs"
    Add_Backpack = (By.ID, "add-to-cart-sauce-labs-backpack")
    cart_icon = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    product_title = (By.CSS_SELECTOR, "a[id='item_4_title_link'] div[class='inventory_item_name ']")
    sort_dropdown =  (By.CLASS_NAME, "product_sort_container")
    product_prices = (By.CLASS_NAME, "inventory_item_price")
    product_names = (By.CLASS_NAME, "inventory_item_name ")
    menu_button = (By.ID, "react-burger-menu-btn")
    logout_button = (By.ID, "logout_sidebar_link")


    def add_backpack_to_cart(self):
          self.click_element(self.Add_Backpack)       

    def click_cart_icon(self):
        self.click_element(self.cart_icon)

    def get_cart_count(self):
        return self.get_text(self.CART_BADGE)

    def get_product_title(self):
        return self.get_text(self.product_title)      

    def get_page_title(self):
        return self.driver.title

    def sort_products_low_to_high(self):
        dropdown = self.driver.find_element(*self.sort_dropdown)
        Select(dropdown).select_by_value("lohi")

    def get_product_prices(self):
        elements = self.driver.find_elements(*self.product_prices)
        return [float(element.text.replace("$", "")) for element in elements]

    def sort_products_z_to_a(self):
        dropdown = self.driver.find_element(*self.sort_dropdown)
        Select(dropdown).select_by_value("za")

    def get_product_names(self):
        eles = WebDriverWait(self.driver, 10).until(EC.visibility_of_all_elements_located(self.product_names))
        return [ele.text for ele in eles]

    def logout(self):
        #self.click_element(self.menu_button)
        self.wait.until(EC.element_to_be_clickable(self.menu_button)).click()
        self.wait.until(EC.element_to_be_clickable(self.logout_button)).click()

        #self.wait_for_element_to_be_visible(self.logout_button)        

    def is_logout_available(self):
        return len(self.driver.find_elements(*self.menu_button)) > 0    