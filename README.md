# mall_ui_auto 电商后台UI自动化测试项目
基于 Python + Selenium + pytest 实现的电商管理后台UI自动化测试，采用PO设计模式，覆盖核心业务流程。

## 技术栈
- 编程语言：Python 3.x
- 自动化框架：Selenium 4.x
- 测试框架：pytest
- 设计模式：PO（Page Object）页面对象模式
- 报告插件：pytest-html、allure-pytest

## 项目覆盖范围
✅ 登录模块：账号密码登录、登录成功/失败校验
✅ 商品模块：商品列表页跳转、商品名称搜索功能
✅ 订单模块：订单列表页跳转、订单号搜索功能

## 项目结构

mall_ui_auto/
├── common/ # 公共方法封装（基础页、工具类等）
├── config/ # 配置文件（账号、超时时间、环境配置等）
├── pages/ # PO 页面对象（每个页面对应一个 py 文件，封装元素定位 + 操作方法）
├── testcases/ # 测试用例（按模块划分，对应页面的测试用例）
├── conftest.py # pytest 全局固件（浏览器初始化、登录前置等）
├── pytest.ini # pytest 运行配置文件
└── 关键元素定位.xlsx # 页面元素定位对照表

## 环境准备
1.  安装Python 3.8及以上版本
2.  安装项目依赖：`pip install -r requirements.txt`
3.  下载对应浏览器版本的ChromeDriver，配置到系统环境变量

## 运行方式
1.  运行全部用例：
    ```bash
    pytest testcases/ -v