from pygments.regexopt import FIRST_ELEMENT
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure

class CheckoutPage(BasePage):
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def fill_checkout_info(self,first_name,last_name,postal_code):
        with allure.step("填写收货信息"):
            self.input_text(self.FIRST_NAME_INPUT,first_name)
            self.input_text(self.LAST_NAME_INPUT,last_name)
            self.input_text(self.POSTAL_CODE_INPUT,postal_code)
            self.click(self.CONTINUE_BUTTON)

    def finish_checkout(self):
        with allure.step("完成结账"):
            self.click(self.FINISH_BUTTON)

    def get_success_message(self):
        return self.get_text(self.COMPLETE_HEADER)