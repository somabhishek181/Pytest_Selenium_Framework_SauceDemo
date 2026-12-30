from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CheckoutPage(BasePage):
  first_name = (By.ID, "first-name")
  last_name = (By.ID, "last-name")
  zip_code = (By.ID, "postal-code")

  continue_button = (By.ID, "continue")
  cancel_button = (By.ID, "cancel")
  finish_button = (By.ID, "finish")
  checkout_items = (By.CLASS_NAME, "cart_item")
  confirmation_msg = (By.CLASS_NAME, "complete-header")
  pdf_generation_button = (By.ID, "generate-pdf-order")
                 
  def enter_user_details(self, first_name, last_name, zip_code):
    self.enter_text(self.first_name, first_name)
    self.enter_text(self.last_name, last_name)
    self.enter_text(self.zip_code, zip_code)

  def click_continue_button(self):
    self.click_element(self.continue_button)

  def click_cancel_button(self):
    self.click_element(self.cancel_button)

  def click_finish_button(self):
    self.click_element(self.finish_button)

  def get_confirmation_msg(self):
    return self.get_text(self.confirmation_msg)

  def get_checkout_items(self):
    products = []
    items = self.driver.find_elements(*self.checkout_items)

    for item in items:
      product = {"name": item.find_element(By.CLASS_NAME, "inventory_item_name").text.strip(),
                 "quantity": int(item.find_element(By.CLASS_NAME, "cart_quantity").text),
                 "price": item.find_element(By.CLASS_NAME, "inventory_item_price").text.strip()
            }
      products.append(product)
    return products  


  def click_pdf_generation_button(self):
    self.click_element(self.pdf_generation_button)  