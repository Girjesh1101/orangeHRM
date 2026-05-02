import allure
import pytest

from conftest import API_BASE_URL, auth_session
from services.admin.job.job_service_api import APIJobService


@allure.title("Test admin api")
class TestAdminAPI:

    @allure.step("get all users")
    def test_get_all_users(self, auth_session):
        admin_service = APIJobService(API_BASE_URL, auth_session)
        response = admin_service.get_all_users()
        print(response.url)
        print(response.headers)
        json_response = response.json()
        print(json_response)
        assert response.status_code == 200
        assert "data" in json_response
        assert json_response["data"] is not None

    @allure.step("get delete user")
    def test_delete_user(self, auth_session):

        user_id = [3]

        admin_service = APIJobService(API_BASE_URL, auth_session)
        response = admin_service.delete_user_by_id(user_id) # single user
        # response = admin_service.delete_user_by_id([3,4,55]) # Multiple users
        json_response = response.json()
        print(json_response)
        assert response.status_code == 200
        assert json_response["data"] == user_id




