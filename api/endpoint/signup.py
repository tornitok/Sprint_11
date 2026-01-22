from requests import Session
from api.http_client import HTTPClient


class Signup(HTTPClient):

    def __init__(self, session: Session, endpoint: str) -> None:
        super().__init__(session, endpoint)
        self.headers = {"Content-Type": "application/json"}

    def sign_up(self, email: str, password: str, submit_password: str):
        payload = {
            "email": email,
            "password": password,
            "submitPassword": submit_password
        }
        response = self.post(self.endpoint, json=payload, headers=self.headers)
        return response

