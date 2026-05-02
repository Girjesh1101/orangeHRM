import allure
from playwright.sync_api import Page


class AdminNavPage:

    def __init__(self , page : Page):
        self.page = page
        self.admin_tab = page.get_by_text("Admin")
        self.job_menu =  page.locator("//span[text()='Job ']")
        self.organization_menu =  page.locator("//span[text()='Organization ']")
        self.qualifications_menu =  page.locator("//span[text()='Qualifications ']")
        self.user_management_menu =  page.locator("//span[text()='User Management ']")

    @allure.step("click admin")
    def click_admin(self):
        self.admin_tab.wait_for(state="visible")
        self.admin_tab.click()

    @allure.step("job")
    def click_job(self):
        self.job_menu.click()

    @allure.step("organization")
    def click_organization(self):
        self.organization_menu.click()

    @allure.step("qualifications")
    def click_qualifications(self):
        self.qualifications_menu.click()

    @allure.step("user_management")
    def click_user_management(self):
        self.user_management_menu.click()