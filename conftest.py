import allure
import pytest
import requests
from playwright.sync_api import sync_playwright

from services.login_services import LoginService
from test_data.factory.login_factory import LoginFactory
from utils.logger import log_file


API_BASE_URL = "http://localhost/web/index.php/api/v2"
BASE_URL = "http://localhost"


@pytest.fixture(scope="session"  )
def auth_session():
    session = requests.Session()
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(f"{BASE_URL}/web/index.php/auth/login")
        login_cred = LoginFactory.get_login_data("admin")
        login_service = LoginService(page)
        login_service.login(login_cred)
        page.wait_for_load_state("networkidle")
        cookies = page.context.cookies()
        browser.close()
    for cookie in cookies:
        session.cookies.set(cookie["name"], cookie["value"])
    return session


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item ,call):
    outcome =yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        page = item.funcargs.get("setup") or item.funcargs.get("page")

        if page:
            screenshot = page.screenshot()
            allure.attach(
                screenshot,
                name="Failure Screenshot",
                attachment_type=allure.attachment_type.PNG
            )
        try:
            with open(log_file, "r") as f:
                allure.attach(
                    f.read(),
                    name="Execution Logs",
                    attachment_type=allure.attachment_type.TEXT
                )
        except FileNotFoundError:
            pass
