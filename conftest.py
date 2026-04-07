import pytest
from selenium import webdriver
from config.settings import IMPLICIT_WAIT, USERNAME, PASSWORD
from pages.login_page import LoginPage

# 全局浏览器驱动，所有测试类共用
@pytest.fixture(scope="class", autouse=False)
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(IMPLICIT_WAIT)
    yield driver
    # 测试结束后自动关闭浏览器
    driver.quit()

# 登录前置操作，需要登录的用例直接引用
@pytest.fixture(scope="class", autouse=False)
def login(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(USERNAME, PASSWORD)
    return driver