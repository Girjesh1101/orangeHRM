import allure

from pages.login.login_page import LoginPage
from utils.screenshot_helper import ScreenshotHelper


class LoginService:
    def __init__(self, page):
        self.page = page
        self.loginObj = LoginPage(page)

    @allure.step("login with credentials")
    def login(self, login):
        self.loginObj.enter_username(login["username"])
        self.loginObj.enter_password(login["password"])
        ScreenshotHelper.get_screenshot(self.page ,"login with credentials")
        self.loginObj.click_login_btn()

    def verify_login(self):
        dashboard_view = self.loginObj.get_dashboard_page_loaded()
        assert dashboard_view == "Dashboard"

    def get_error(self):
        err_msg= self.loginObj.get_error_message()
        ScreenshotHelper.get_screenshot(self.page ,"Error message is displayed")
        assert err_msg == "Invalid credentials"