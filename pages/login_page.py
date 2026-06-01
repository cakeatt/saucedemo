from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure

class LoginPage(BasePage):
    user_input=(By.ID,"user-name")
    pwd_input=(By.ID,"password")
    login_but=(By.ID,"login-button")
    error_message=(By.TAG_NAME,"h3")

    def login(self,username,password):
        with allure.step(f"登录用户:{username}"):
            self.input_text(self.user_input,username)
            self.input_text(self.pwd_input,password)
            self.click(self.login_but)

    def get_error_message(self):
        return self.get_text(self.error_message)