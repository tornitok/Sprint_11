from utils.test_data import EXISTING_USER
from api.schemas.signin_schemas import SigninResponse


class TestSignin:

    def test_signin_existing_user_success(self, signin_client):
        response = signin_client.sign_in(EXISTING_USER["email"], EXISTING_USER["password"])

        assert response.status_code == 201
        signin_response = SigninResponse(**response.json())
        assert signin_response.user.email == EXISTING_USER["email"]

