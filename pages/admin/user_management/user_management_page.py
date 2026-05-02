from playwright.sync_api import Page


class UserManagementPage:

    def __init__(self , page : Page):
        self.page = page
        self.admin_btn = page.locator('[href="/web/index.php/admin/viewAdminModule"]')
        self.input_username = page.locator(".oxd-form-row .oxd-input")

