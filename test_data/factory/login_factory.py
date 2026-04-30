class LoginFactory:

    @staticmethod
    def get_login_data(login_type):
        login_data= {

            "admin":{
                "username":"premg",
                "password":"Automation@2026"
            },
            "employee":{
                "username":"test",
                "password":"Automation@2026"
            },
            "invalid":{
                "username":"wrong",
                "password":"wrong_password"
            }

        }
        return login_data[login_type]
