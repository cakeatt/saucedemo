import allure
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from common.config import VALID_USER

@allure.feature("完整购物流程")
class TestCheckoutFlow:

    @allure.story("全流程")
    @allure.title("登录->添加商品->购物车->结账->完成")
    def test_full_checkout_flow(self, driver):
        # 1. 登录
        login_page = LoginPage(driver)
        login_page.open_url("https://www.saucedemo.com")
        login_page.login(VALID_USER["username"], VALID_USER["password"])

        # 2. 添加商品
        inventory_page = InventoryPage(driver)
        inventory_page.add_first_product_to_cart()
        cart_count = inventory_page.get_cart_count()
        assert cart_count == 1

        # 3. 进入购物车
        inventory_page.go_to_cart()
        cart_page = CartPage(driver)
        assert cart_page.get_cart_item_count() == 1

        # 4. 去结账
        cart_page.proceed_to_checkout()

        # 5. 填写信息
        checkout_page = CheckoutPage(driver)
        checkout_page.fill_checkout_info("Test", "User", "12345")

        # 6. 完成结账
        checkout_page.finish_checkout()
        success_msg = checkout_page.get_success_message()
        assert "Thank you for your order" in success_msg
        allure.attach(success_msg, "成功消息", allure.attachment_type.TEXT)