from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from common.base_page import BasePage
from config.settings import LOGIN_URL, BASE_URL, EXPLICIT_WAIT

class LoginPage(BasePage):
    # 页面元素定位器
    username_input = (By.XPATH, '//input[@placeholder="请输入用户名"]')
    password_input = (By.XPATH, '//input[@placeholder="请输入密码"]')
    login_button = (By.XPATH, '//button[span[normalize-space()="登录"]]')
    home_menu = (By.XPATH, '//div[contains(@class,"el-submenu__title") and span[normalize-space()="首页"]]')

    # 打开登录页
    def open_login_page(self):
        self.open_url(LOGIN_URL)

    # 登录核心操作
    def login(self, username, password):
        # 用户名输入
        username_ele = self.find_element(self.username_input)
        username_ele.send_keys(Keys.CONTROL, 'a')
        username_ele.send_keys(Keys.BACKSPACE)
        username_ele.send_keys(username)

        # 密码输入：同样清空再输入
        password_ele = self.find_element(self.password_input)
        password_ele.send_keys(Keys.CONTROL, 'a')
        password_ele.send_keys(Keys.BACKSPACE)
        password_ele.send_keys(password)

        # 点击登录
        self.click_element(self.login_button)

    # 判断是否登录成功（双重验证，100%准确）
    def is_login_success(self):
        try:
            # 第一步：等待URL跳转，确认离开登录页
            WebDriverWait(self.driver, EXPLICIT_WAIT).until(
                lambda driver: "login" not in driver.current_url
            )
            print(f"页面跳转成功，当前地址：{self.driver.current_url}")

            # 第二步：关闭首页二维码弹窗（避免遮挡元素）
            try:
                close_dialog_btn = (By.XPATH, '//button[contains(@class,"el-dialog__close")]')
                WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable(close_dialog_btn)).click()
                print("已关闭首页弹窗")
            except:
                print("无弹窗，跳过关闭")

            # 第三步：验证首页菜单可见，确认登录成功
            WebDriverWait(self.driver, EXPLICIT_WAIT).until(
                EC.visibility_of_element_located(self.home_menu)
            )
            print("首页菜单可见，登录成功")
            return True

        except Exception as e:
            print(f"登录验证失败，错误原因：{str(e)}")
            return False