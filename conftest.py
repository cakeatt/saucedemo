import pytest
import allure
from selenium import webdriver
from common.logger import get_logger
from pages.login_page import LoginPage
from common.config import VALID_USER,BASE_URL

logger=get_logger()

@pytest.fixture(scope='function')
def driver():
    d=webdriver.Edge()
    yield d
    d.quit()

@pytest.fixture(scope='function')
def logged_in_driver(driver):
    login_page = LoginPage(driver)
    login_page.open_url(BASE_URL)
    login_page.login(VALID_USER["username"], VALID_USER["password"])
    yield driver

