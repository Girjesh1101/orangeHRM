class LoginBuilder:
    def __init__(self):
        self.username = None
        self.password = None

    def with_username(self, username):
        self.username = username
        return self

    def with_password(self, password):
        self.password = password
        return self

    def build(self):
        return {
            "username": self.username,
            "password": self.password
        }