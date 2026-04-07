import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from selenium import webdriver
from config.settings import USERNAME, PASSWORD, IMPLICIT_WAIT
from pages.login_page import LoginPage

class TestLogin:
    def setup_class(self):
        # 初始化浏览器，添加窗口最大化和隐式等待
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.implicitly_wait(IMPLICIT_WAIT)
        self.login_page = LoginPage(self.driver)

    def teardown_class(self):
        # 测试结束关闭浏览器
        self.driver.quit()

    def test_login_success(self):
        """测试用例：正常登录成功"""
        # 1. 打开登录页
        self.login_page.open_login_page()
        # 2. 执行登录
        self.login_page.login(USERNAME, PASSWORD)
        # 3. 验证登录成功
        assert self.login_page.is_login_success(), "登录失败，未进入首页"