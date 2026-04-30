import allure
import pytest
from playwright.sync_api import Page

from conftest import BASE_URL
from services.login_services import LoginService
from test_data.factory.login_factory import LoginFactory


@allure.title("Login Test")
class TestLogin:

    @pytest.mark.login
    def test_login_with_valid_credentials(self, page: Page):
        page.goto(f"{BASE_URL}/web/index.php/auth/login")

        login_cred = LoginFactory.get_login_data("admin")
        login_service = LoginService(page)
        login_service.login(login_cred)
        login_service.verify_login()

    @pytest.mark.login
    def test_login_with_invalid_credentials(self, page: Page):
        page.goto(f"{BASE_URL}/web/index.php/auth/login")

        login_cred = LoginFactory.get_login_data("invalid")
        login_service = LoginService(page)
        login_service.login(login_cred)
        login_service.get_error()

