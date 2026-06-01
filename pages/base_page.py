import allure
from mypyc.primitives.exc_ops import raise_exception_op
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from common.logger import get_logger

logger=get_logger()

class BasePage:
    def __init__(self, driver):
        self.driver=driver

    def open_url(self,url):
        with allure.step(f"打开url:{url}"):
            self.driver.get(url)
            logger.info(f"打开页面:{url}")

    def find_element(self,locator,timeout=10):
        try:
            element=WebDriverWait(self.driver,timeout).until(EC.visibility_of_element_located(locator))
            return element
        except TimeoutException:
            logger.error(f"元素未找到{locator}")
            raise

    def click(self,locator):
        with allure.step(f"点击元素:{locator}"):
            element=WebDriverWait(self.driver,10).until(EC.element_to_be_clickable(locator))
            element.click()
            logger.info(f"点击元素:{locator}")

    def input_text(self,locator,text):
        with allure.step(f"输入文本:{text}"):
            element=self.find_element(locator)
            element.clear()
            element.send_keys(text)
            logger.info(f"输入文本:{text}")

    def get_text(self,locator):
        return self.find_element(locator).text
