import allure
from playwright.sync_api import Page


class ScreenshotHelper:

    @staticmethod
    def get_screenshot(page : Page , name):
        screenshot = page.screenshot(full_page=True)
        allure.attach(screenshot , attachment_type=allure.attachment_type.PNG)
