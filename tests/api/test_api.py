import requests
from playwright.sync_api import Page

from conftest import API_BASE_URL


def test_create_user(auth_session):
    response = auth_session.get(f"{API_BASE_URL}/admin/users")
    print(response.url)
    json_response = response.json()
    print(json_response)

