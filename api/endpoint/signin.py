from requests import Session
from api.http_client import HTTPClient


class Signin(HTTPClient):

    def __init__(self, session: Session, endpoint: str) -> None:
        super().__init__(session, endpoint)
        self.headers = {"Content-Type": "application/json"}

    def sign_in(self, email: str, password: str):
        payload = {
            "email": email,
            "password": password
        }
        response = self.post(self.endpoint, json=payload, headers=self.headers)
        return response
