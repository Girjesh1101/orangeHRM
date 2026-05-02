import allure
from playwright.sync_api import Page

from pages.admin.admin_dashboard_page.admin_dashboard_page import AdminNavPage
from utils.screenshot_helper import ScreenshotHelper


class JobPage:

    def __init__(self , page : Page):
        self.page = page
        self.admin_nav = AdminNavPage(self.page)

        # dropdown containers
        self.dropdown = page.locator(".oxd-dropdown-menu")

        self.job_titles = page.get_by_role("menuitem", name="Job Titles")
        self.employment_status = page.get_by_role("menuitem", name="Employment Status")
        self.jay_grade = page.get_by_role("menuitem", name="Pay Grades")

        #Job titles Locators
        self.add_btn = page.get_by_text("Add")
        self.input_job_titles = page.locator(".oxd-form-row .oxd-input")
        self.input_job_description = page.get_by_placeholder("Type description here")
        self.upload_file = page.locator(".oxd-file-button")
        self.label_upload_text = page.locator(".oxd-file-input-div")
        self.input_add_note = page.get_by_placeholder("Add note")
        self.btn_save = page.get_by_role("button", name="Save")

    @allure.step("click on job titles")
    def click_job_titles(self):
        self.admin_nav.job_menu.click()
        self.job_titles.click()

    @allure.step("click on Add")
    def click_add(self):
        self.add_btn.click()

    @allure.step("fill job titles")
    def enter_job_titles(self, job_titles):
        self.input_job_titles.fill(job_titles)

    @allure.step("enter job description")
    def enter_job_description(self, job_description):
        self.input_job_description.fill(job_description)

    @allure.step("upload file")
    def upload_file(self, file_name):
        self.upload_file.set_input_files(file_name)

    @allure.step("verify file name")
    def get_file_name(self):
        return self.label_upload_text.inner_text()

    @allure.step("enter add note")
    def enter_add_note(self, add_note):
        self.input_add_note.fill(add_note)

    @allure.step("click save")
    def click_save(self):
        self.btn_save.click()

