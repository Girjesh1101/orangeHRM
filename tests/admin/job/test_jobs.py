import time

import allure
import pytest
from playwright.sync_api import Page

from conftest import BASE_URL
from services.admin.job.job_service import JobService
from services.login_services import LoginService
from test_data.factory.admin.job.job_factory import JobDataFactory
from test_data.factory.login_factory import LoginFactory

@allure.title("Test Jobs")
class TestJob:


    @pytest.mark.job
    def test_add_job_title(self, page: Page):
        page.goto(f"{BASE_URL}/web/index.php/auth/login")

        #login
        login_cred = LoginFactory.get_login_data("admin")
        login_service = LoginService(page)
        login_service.login(login_cred)
        login_service.verify_login()

        job_data = JobDataFactory.get_job_title("random")
        print("data : ", job_data)
        job_service = JobService(page)
        job_service.create_job(job_data)
        time.sleep(3)
        job_service.verify_job(job_data["title"])
        time.sleep(3)

    @pytest.mark.deleteJob
    def test_delete_job_title(self, page: Page):
        page.goto(f"{BASE_URL}/web/index.php/auth/login")

        #login
        login_cred = LoginFactory.get_login_data("admin")
        login_service = LoginService(page)
        login_service.login(login_cred)
        login_service.verify_login()

        #delete job
        job_service = JobService(page)
        job_service.delete_job()
        title , message = job_service.verify_job_deleted()
        assert title == "Success"
        assert message == "Successfully Deleted"
        time.sleep(3)



