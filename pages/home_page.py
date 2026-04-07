from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from common.base_page import BasePage
from config.settings import EXPLICIT_WAIT

class HomePage(BasePage):
    # 1. 侧边栏展开按钮
    hamburger_btn = (By.XPATH, "//div[contains(@class, 'hamburger')]")
    
    # 2. 商品模块
    # 一级菜单：商品
    goods_menu = (By.XPATH, "//div[contains(@class,'el-submenu__title') and contains(.,'商品')]")
    # 二级菜单：商品列表（锁定a标签，正常跳转）
    goods_list_menu = (By.XPATH, "//a[contains(@href, '/pms/product') and contains(., '商品列表')]")
    
    # 3. 订单模块
    # 一级菜单：订单
    order_menu = (By.XPATH, "//div[contains(@class,'el-submenu__title') and contains(.,'订单')]")
    # 二级菜单：订单列表
    order_list_menu = (By.XPATH, "//a[contains(@href, '/oms/order') and contains(., '订单列表')]")

    # 4. 侧边栏容器
    #sidebar_container = (By.XPATH, "//div[contains(@class, 'sidebar-container')]")

    # 通用：关闭首页弹窗（避免遮挡元素）
    def close_dialog(self):
        try:
            close_btn = (By.XPATH, '//button[contains(@class,"el-dialog__close")]')
            WebDriverWait(self.driver, 3).until(EC.element_to_be_clickable(close_btn)).click()
        except:
            pass  # 无弹窗直接跳过

    # 通用：确保侧边栏展开
    def ensure_sidebar_open(self):
        try:
            # 第一步：先检查商品菜单是否已经可见（侧边栏展开的核心标志）
            WebDriverWait(self.driver, 3).until(
                EC.visibility_of_element_located(self.goods_menu)
            )
            print("✅ 侧边栏已展开，无需操作")
            return  # 已经展开，直接返回，不做任何操作！
        except Exception:
            # 商品菜单不可见 → 侧边栏是收起状态，需要点击展开
            print("⚠️ 侧边栏未展开，点击汉堡按钮展开...")
            # 点击汉堡按钮
            self.click_element(self.hamburger_btn)
            # 点击后，等待商品菜单可见，确保展开成功
            WebDriverWait(self.driver, EXPLICIT_WAIT).until(
                EC.visibility_of_element_located(self.goods_menu)
            )
            print("✅ 侧边栏展开成功")

    # 进入商品列表页完整流程
    def go_to_goods_list(self):
        # 1. 关闭弹窗
        self.close_dialog()
        # 2. 确保侧边栏展开（不会误点已经展开的）
        self.ensure_sidebar_open()
        
        # 3. 点击商品主菜单展开二级菜单
        self.click_element(self.goods_menu)
        # 4. 等待商品列表菜单可点击
        WebDriverWait(self.driver, EXPLICIT_WAIT).until(EC.element_to_be_clickable(self.goods_list_menu))
        # 5. 点击进入商品列表
        self.click_element(self.goods_list_menu)
        # 6. 等待URL跳转，验证进入成功
        WebDriverWait(self.driver, EXPLICIT_WAIT).until(EC.url_contains("/pms/product"))
        print("✅ 成功进入商品列表页")

    # 进入订单列表页完整流程（和商品逻辑统一）
    def go_to_order_list(self):
        # 1. 关闭弹窗
        self.close_dialog()
        # 2. 确保侧边栏展开（不会误点已经展开的）
        self.ensure_sidebar_open()
        
        # 3. 点击订单主菜单展开二级菜单
        self.click_element(self.order_menu)
        # 4. 等待订单列表菜单可点击
        WebDriverWait(self.driver, EXPLICIT_WAIT).until(EC.element_to_be_clickable(self.order_list_menu))
        # 5. 点击进入订单列表
        self.click_element(self.order_list_menu)
        # 6. 等待URL跳转，验证进入成功
        WebDriverWait(self.driver, EXPLICIT_WAIT).until(EC.url_contains("/oms/order"))
        print("✅ 成功进入订单列表页")