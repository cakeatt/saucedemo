import allure
from pages.login_page import LoginPage
from common.config import VALID_USER, INVALID_USER

@allure.feature("登录模块")
class TestLogin:

    @allure.story("正常登录")
    @allure.title("使用有效账号登录，应跳转到商品页")
    def test_valid_login(self, driver):
        login_page = LoginPage(driver)
        login_page.open_url("https://www.saucedemo.com")
        login_page.login(VALID_USER["username"], VALID_USER["password"])
        assert "inventory.html" in driver.current_url
        allure.attach(driver.current_url, "当前URL", allure.attachment_type.TEXT)

    @allure.story("异常登录")
    @allure.title("使用无效账号登录，应显示错误提示")
    def test_invalid_login(self, driver):
        login_page = LoginPage(driver)
        login_page.open_url("https://www.saucedemo.com")
        login_page.login(INVALID_USER["username"], INVALID_USER["password"])
        error_msg = login_page.get_error_message()
        assert "Username and password do not match" in error_msg
        allure.attach(error_msg, "错误信息", allure.attachment_type.TEXT)