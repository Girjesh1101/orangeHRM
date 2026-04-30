import allure
from playwright.sync_api import Page


class LoginPage:

    def __init__(self, page: Page):
        self.page = page
        self.username = page.get_by_placeholder("Username")
        self.password = page.get_by_placeholder("Password")
        self.login_btn = page.get_by_role("button", name=" Login ")
        self.dashboard_page_loaded = page.locator("h6")
        self.error_msg = page.locator("p")

    @allure.step("enter username")
    def enter_username(self, username):
        self.username.fill(username)

    @allure.step("enter password")
    def enter_password(self, password):
        self.password.fill(password)

    @allure.step("click login btn")
    def click_login_btn(self):
        self.login_btn.click()

    @allure.step("verify Dashboard loaded ")
    def get_dashboard_page_loaded(self):
        return self.dashboard_page_loaded.first.inner_text()

    @allure.step("get error message")
    def get_error_message(self):
        self.page.wait_for_load_state("networkidle")
        return self.error_msg.first.inner_text()
