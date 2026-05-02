import json

import allure

from utils.json_writer import write_json


class APIJobService:

    def __init__(self, api_base_url , session):
        self.api_base_url = api_base_url
        self.requests =session

    @allure.step("get all users")
    def get_all_users(self):
        response = self.requests.get(f"{self.api_base_url}/admin/users")
        try:
            data = response.json()
        except ValueError:
            data = {"error": response.text}

        write_json(json.dumps(data, indent=2), "user","get_all_user_response")
        allure.attach(json.dumps(data, indent=2), "Response",attachment_type= allure.attachment_type.JSON)
        return response




    @allure.step("delete user")
    def delete_user_by_id(self, user_id):
        response = self.requests.delete(f"{self.api_base_url}/admin/users" , json={"ids": user_id})
        try:
            data = response.json()
        except ValueError:
            data = {"error": response.text}
        write_json(json.dumps(data, indent=2), "user","delete_user_by_id_response")
        allure.attach(json.dumps(data, indent=2), "Response",attachment_type= allure.attachment_type.JSON)
        return response