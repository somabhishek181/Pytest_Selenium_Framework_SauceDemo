from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    UserName = (By.ID, "user-name")
    Password = (By.ID, "password")
    LoginButton = (By.ID, "login-button")
    ErrorMessage = (By.CSS_SELECTOR, "h3[role='alert']")

    def open_login_page(self):
        self.driver.get("https://www.saucedemo.com/")

    def login(self, username, password):
        self.enter_text(self.UserName, username)  
        self.enter_text(self.Password, password)
        self.click_element(self.LoginButton)

    def get_error_message(self):
        return self.get_text(self.ErrorMessage)