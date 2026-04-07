from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from common.base_page import BasePage
from config.settings import EXPLICIT_WAIT

class GoodsPage(BasePage):
    # 商品列表页元素定位
    # 商品名称搜索输入框
    search_input = (By.XPATH, '//input[@placeholder="商品名称"]')
    # 查询结果按钮
    search_button = (By.XPATH, "//button[span[normalize-space()='查询结果']]")
    # 商品名称列表
    goods_name_loc = (By.XPATH, "//td[count(//thead//th[normalize-space()='商品名称']/preceding-sibling::th)+1]//div[@class='cell']/p[1]")

    def search_goods(self, goods_name):
        # 1. 等待输入框可操作，清空后输入关键词
        input_ele = WebDriverWait(self.driver, EXPLICIT_WAIT).until(
            EC.element_to_be_clickable(self.search_input)
        )
        input_ele.clear()
        input_ele.send_keys(goods_name)

        # 2. 等待搜索按钮可操作，点击触发搜索
        btn_ele = WebDriverWait(self.driver, EXPLICIT_WAIT).until(
            EC.element_to_be_clickable(self.search_button)
        )
        btn_ele.click()

        # 3. 核心：等待表格重新渲染完成
        WebDriverWait(self.driver, EXPLICIT_WAIT).until(
            EC.visibility_of_all_elements_located(self.goods_name_loc)
        )
        # 额外等待1秒，彻底避免异步加载延迟
        import time
        time.sleep(1)

    def get_goods_name_list(self):
        # 每次获取都重新定位元素，确保拿到最新DOM的元素
        elements = WebDriverWait(self.driver, EXPLICIT_WAIT).until(
            EC.presence_of_all_elements_located(self.goods_name_loc)
        )
        # 遍历取text，过滤空值
        return [element.text.strip() for element in elements if element.text.strip()]