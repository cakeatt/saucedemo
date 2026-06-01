import allure
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from common.config import VALID_USER

@allure.feature("购物车功能")
class TestAddToCart:

    @allure.story("添加商品")
    @allure.title("登录后添加商品到购物车，角标应增加")
    def test_add_to_cart(self, driver):
        login_page = LoginPage(driver)
        login_page.open_url("https://www.saucedemo.com")
        login_page.login(VALID_USER["username"], VALID_USER["password"])

        inventory_page = InventoryPage(driver)
        before_count = inventory_page.get_cart_count()
        inventory_page.add_first_product_to_cart()
        after_count = inventory_page.get_cart_count()
        assert after_count == before_count + 1
        allure.attach(f"添加后数量: {after_count}", "结果", allure.attachment_type.TEXT)