from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure

class CartPage(BasePage):
    checkout_btn=(By.ID,"checkout")
    remove_btn=(By.XPATH,"//button[contains(@id,'remove')]")
    cart_item=(By.CLASS_NAME,"cart_item")

    def get_cart_item_count(self):
        items=self.driver.find_elements(*self.cart_item)
        return len(items)

    def proceed_to_checkout(self):
        with allure.step("进入结账流程"):
            self.click(self.checkout_btn)

    def remove_first_item(self):
        with allure.step("移除第一个商品"):
            self.click(self.remove_btn)