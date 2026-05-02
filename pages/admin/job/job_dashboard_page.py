import allure
from playwright.sync_api import Page, expect


class JobDashboardPage:
    def __init__(self , page: Page):
        self.page = page
        self.all_rows = page.locator(".oxd-table-card")
        self.checkbox = page.locator(".oxd-table-card input[type='checkbox']")
        self.job_title_rows = page.locator('.oxd-table-card [role="row"] div:nth-child(2) div')
        self.job_description = page.locator('.oxd-table-card [role="row"] div:nth-child(3)')
        self.delete = page.locator("button .bi-trash")
        self.btn_edit = page.locator("button .bi-pencil-fill")
        self.delete_btn = page.get_by_role("button", name=" Yes, Delete ")
        self.toast = page.locator(".oxd-toast-content")
        self.toast_message = page.locator(".oxd-text--toast-message")
        self.toast_title = page.locator(".oxd-text--toast-title")


    @allure.step("Verify job title")
    def verify_job_title(self, job_title_name):
        self.all_rows.first.wait_for(state="visible")
        job_title = self.job_title_rows.filter(has_text=job_title_name).first.inner_text()
        assert  job_title == job_title_name

    @allure.step("Verify job description")
    def verify_job_description(self, job_description):
        job_description = self.all_rows.locator(self.job_description).filter(has_text=job_description).inner_text()
        assert job_description == job_description

    @allure.step("Delete job title")
    def delete_job_title(self, job_title_name):
        row = self.all_rows.filter(has_text=job_title_name).first
        row.first.wait_for(state="visible")
        row.locator(".oxd-checkbox-input").click()
        row.locator("button:has(.bi-trash)").click()
        self.delete_btn.wait_for(state="visible")
        self.delete_btn.click()

    @allure.step("verify Toast title")
    def verify_toast_title(self):
        self.toast.wait_for(state="visible")
        return self.toast_title.inner_text()

    @allure.step("verify Toast message")
    def verify_toast_message(self):
        return self.toast_message.inner_text()

    @allure.step("capture first job title")
    def capture_job_title(self):
        self.job_title_rows.first.wait_for(state="visible")
        return self.job_title_rows.first.inner_text()
