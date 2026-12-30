from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):
  Product_name = (By.CLASS_NAME, "inventory_item_name")
  Checkout_button = (By.ID, "checkout")
  Remove_button = (By.XPATH, "(//button[normalize-space()='Remove'])[1]")

  def get_product_name(self):
    return self.get_text(self.Product_name)

  def click_checkout_button(self):
    self.click_element(self.Checkout_button)

  def click_remove_button(self):
    self.click_element(self.Remove_button)
       
