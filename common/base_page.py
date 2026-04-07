from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config.settings import EXPLICIT_WAIT

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    # 打开页面
    def open_url(self, url):
        self.driver.get(url)

    # 显式等待定位元素（解决页面加载慢、元素找不到的核心问题）
    def find_element(self, locator):
        return WebDriverWait(self.driver, EXPLICIT_WAIT).until(
            EC.presence_of_element_located(locator)
        )

    # 定位多个元素
    def find_elements(self, locator):
        return WebDriverWait(self.driver, EXPLICIT_WAIT).until(
            EC.presence_of_all_elements_located(locator)
        )

    # 输入内容
    def send_keys(self, locator, text):
        self.find_element(locator).clear()
        self.find_element(locator).send_keys(text)

    # 点击元素
    def click_element(self, locator):
        WebDriverWait(self.driver, EXPLICIT_WAIT).until(
            EC.element_to_be_clickable(locator)
        ).click()

    # 获取元素文本
    def get_element_text(self, locator):
        return self.find_element(locator).text

    # 获取页面标题
    def get_page_title(self):
        return self.driver.title

    # 关闭浏览器
    def quit_browser(self):
        self.driver.quit()