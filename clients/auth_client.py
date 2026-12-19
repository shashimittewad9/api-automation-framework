from clients.base_client import BaseClient


class AuthClient(BaseClient):
    def create_token(self, username: str, password: str):
        return self.post("/auth", json={"username": username, "password": password})
