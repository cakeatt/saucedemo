from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure

class InventoryPage(BasePage):
    add_to_cart_btn=(By.XPATH,"//button[contains(@id,'add-to-cart')]")
    shopping_cart_badge=(By.CLASS_NAME, "shopping_cart_badge")
    cart_link=(By.CLASS_NAME,"shopping_cart_link")

    def add_first_product_to_cart(self):
        with allure.step("添加第一个商品到购物车"):
            self.click(self.add_to_cart_btn)

    def get_cart_count(self):
        try:
            text=self.get_text(self.shopping_cart_badge)
            return int(text)
        except:
            return 0

    def go_to_cart(self):
        with allure.step("前往购物车"):
            self.click(self.cart_link)