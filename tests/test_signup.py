from utils.test_data import EXISTING_USER
from api.schemas.signup_schemas import SignupResponse


class TestSignup:

    def test_signup_new_user_success(self, signup_client, new_user_email):
        password = "Test1234!"
        response = signup_client.sign_up(new_user_email, password, password)

        assert response.status_code == 201
        signup_response = SignupResponse(**response.json())
        assert signup_response.user.email == new_user_email

    def test_signup_existing_user_returns_error(self, signup_client):
        response = signup_client.sign_up(
            EXISTING_USER["email"],
            EXISTING_USER["password"],
            EXISTING_USER["password"]
        )

        assert response.status_code == 400

