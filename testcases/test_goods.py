import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from selenium import webdriver
from config.settings import USERNAME, PASSWORD, IMPLICIT_WAIT
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.goods_page import GoodsPage

class TestGoods:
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
        self.goods_page = GoodsPage(self.driver)

        # 前置：登录系统
        self.login_page.open_login_page()
        self.login_page.login(USERNAME, PASSWORD)
        assert self.login_page.is_login_success(), "前置登录失败"

    def teardown_class(self):
        self.driver.quit()

    def test_enter_goods_list(self):
        """测试用例：进入商品列表页"""
        self.home_page.go_to_goods_list()
        assert "/pms/product" in self.driver.current_url, "进入商品列表页失败"

    def test_search_goods(self):
        """测试用例：商品搜索功能"""
        # 前置：确保在商品列表页
        if "/pms/product" not in self.driver.current_url:
            self.home_page.go_to_goods_list()

        # 搜索关键词
        search_keyword = "华为"
        # 执行搜索
        self.goods_page.search_goods(search_keyword)
        # 获取搜索结果（每次都重新定位元素，无stale风险）
        result_list = self.goods_page.get_goods_name_list()

        # 打印调试信息
        print(f"✅ 搜索【{search_keyword}】获取到商品列表：{result_list}")

        # 断言验证
        assert len(result_list) > 0, f"❌ 搜索【{search_keyword}】结果为空，搜索功能异常"
        for goods_name in result_list:
            assert search_keyword in goods_name, f"❌ 商品【{goods_name}】不包含关键词【{search_keyword}】，搜索异常"