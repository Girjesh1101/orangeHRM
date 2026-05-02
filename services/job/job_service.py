import allure
from playwright.sync_api import Page

from pages.admin.admin_dashboard_page.admin_dashboard_page import AdminNavPage
from pages.admin.job.job_dashboard_page import JobDashboardPage
from pages.admin.job.job_titles_page import JobPage
from utils.screenshot_helper import ScreenshotHelper


class JobService:
    def __init__(self , page : Page):
        self.page = page
        self.admin_nav_page = AdminNavPage(page)
        self.job_page = JobPage(page)
        self.job_dashboard = JobDashboardPage(page)


    @allure.step("create job")
    def create_job(self, job_data):
        self.admin_nav_page.click_admin()
        self.job_page.click_job_titles()
        self.job_page.click_add()
        self.job_page.enter_job_titles(job_data["title"])
        self.job_page.enter_job_description(job_data["description"])
        # self.job_page.upload_file(job_data["file"])
        # file_name = self.job_page.get_file_name()
        # assert  file_name == job_data["file"]
        self.job_page.enter_add_note(job_data["note"])
        ScreenshotHelper.get_screenshot(self.page, "Job Titles Details")
        self.job_page.click_save()


    @allure.step("verify job has created")
    def verify_job(self, job_title):
        self.job_dashboard.verify_job_title(job_title)
        ScreenshotHelper.get_screenshot(self.page, "verify Job Titles Details")

    @allure.step("delete job")
    def delete_job(self):
        self.admin_nav_page.click_admin()
        self.job_page.click_job_titles()
        job_title = self.job_dashboard.capture_job_title()
        print("title : ",job_title)
        self.job_dashboard.delete_job_title(job_title)
        ScreenshotHelper.get_screenshot(self.page, "Job Deleted")

    def verify_job_deleted(self):
        title = self.job_dashboard.verify_toast_title()
        message = self.job_dashboard.verify_toast_message()
        return  title , message

