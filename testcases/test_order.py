import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from selenium import webdriver
from config.settings import USERNAME, PASSWORD, IMPLICIT_WAIT
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.order_page import OrderPage

class TestOrder:
    def setup_class(self):
        # 初始化浏览器，稳定化配置
        options = webdriver.ChromeOptions()
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)
        options.add_argument("--disable-popup-blocking")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")

        self.driver = webdriver.Chrome(options=options)
        self.driver.maximize_window()
        self.driver.implicitly_wait(IMPLICIT_WAIT)

        # 初始化页面对象
        self.login_page = LoginPage(self.driver)
        self.home_page = HomePage(self.driver)
        self.order_page = OrderPage(self.driver)

        # 前置：登录系统
        self.login_page.open_login_page()
        self.login_page.login(USERNAME, PASSWORD)
        assert self.login_page.is_login_success(), "前置登录失败"

    def teardown_class(self):
        self.driver.quit()

    def test_enter_order_list(self):
        """测试用例：进入订单列表页（正确断言：看URL，不是看标题）"""
        self.home_page.go_to_order_list()
        # 断言URL包含订单列表特征，不断言title
        assert "/oms/order" in self.driver.current_url, "进入订单列表页失败，URL不匹配"
        print("✅ 进入订单列表页成功")

    def test_search_order(self):
        """测试用例：订单搜索功能"""
        # 前置：确保在订单列表页
        if "/oms/order" not in self.driver.current_url:
            self.home_page.go_to_order_list()

        search_keyword = "201809150101000001"

        self.order_page.search_order(search_keyword)
        # 获取搜索结果（每次都重新定位元素，无stale风险）
        result_list = self.order_page.get_order_id_list()

        # 打印调试信息
        print(f"✅ 搜索【{search_keyword}】获取到订单列表：{result_list}")

        # 断言验证
        assert len(result_list) > 0, f"❌ 搜索【{search_keyword}】结果为空，搜索功能异常"
        for order_id in result_list:
            assert search_keyword in order_id, f"❌ 订单【{order_id}】不包含关键词【{search_keyword}】，搜索异常"