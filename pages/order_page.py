from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from common.base_page import BasePage
from config.settings import EXPLICIT_WAIT

class OrderPage(BasePage):
    # 订单列表页元素定位
    search_input = (By.XPATH, '//input[@placeholder="订单编号"]')  # 订单号搜索框
    search_button = (By.XPATH, '//button[span[normalize-space()="查询搜索"]]')  # 查询按钮
    order_id_loc = (By.XPATH, '//td[count(//th[normalize-space()="订单编号"]/preceding-sibling::th)+1]//div[@class="cell"]')  # 订单号列表

    # 订单搜索操作
    def search_order(self, order_id):
        # 1. 等待输入框可操作，清空后输入关键词
        input_ele = WebDriverWait(self.driver, EXPLICIT_WAIT).until(
            EC.element_to_be_clickable(self.search_input)
        )
        input_ele.clear()
        input_ele.send_keys(order_id)

        # 2. 等待搜索按钮可操作，点击触发搜索
        btn_ele = WebDriverWait(self.driver, EXPLICIT_WAIT).until(
            EC.element_to_be_clickable(self.search_button)
        )
        btn_ele.click()

        # 3. 核心：等待表格重新渲染完成（等待所有订单号元素可见）
        WebDriverWait(self.driver, EXPLICIT_WAIT).until(
            EC.visibility_of_all_elements_located(self.order_id_loc)
        )
        # 兜底等待1秒，彻底解决异步加载延迟
        import time
        time.sleep(1)

    # 获取搜索结果的订单号列表
    def get_order_id_list(self):
        # 每次获取都重新定位元素，确保拿到最新DOM的元素
        elements = WebDriverWait(self.driver, EXPLICIT_WAIT).until(
            EC.presence_of_all_elements_located(self.order_id_loc)
        )
        # 过滤空文本，只返回有效订单号（订单号通常长度>5，包含数字）
        return [element.text.strip() for element in elements if element.text.strip() and len(element.text.strip()) > 5]