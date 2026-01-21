import pytest
from requests import Session
from config import URL, Endpoints
from api.endpoint.signup import Signup
from api.endpoint.signin import Signin
from api.endpoint.create_listing import CreateListing
from api.endpoint.delete_listing import DeleteListing
from utils.helpers import generate_email
from utils.test_data import EXISTING_USER, LISTING_DATA


@pytest.fixture
def session():
    return Session()


@pytest.fixture
def signup_client(session):
    return Signup(session, URL.BASE_URL + Endpoints.SIGN_UP)


@pytest.fixture
def signin_client(session):
    return Signin(session, URL.BASE_URL + Endpoints.SIGN_IN)


@pytest.fixture
def listing_client(session):
    return CreateListing(session, URL.BASE_URL + Endpoints.CREATE_AD)


@pytest.fixture
def delete_listing_client(session):
    return DeleteListing(session, URL.BASE_URL + Endpoints.DELETE_AD)


@pytest.fixture
def new_user_email():
    return generate_email()


@pytest.fixture
def auth_token(signin_client):
    response = signin_client.sign_in(EXISTING_USER["email"], EXISTING_USER["password"])
    return response.json()["token"]["access_token"]


@pytest.fixture
def created_listing(listing_client, delete_listing_client, auth_token):
    response = listing_client.create_listing(
        token=auth_token,
        name=LISTING_DATA["name"],
        category=LISTING_DATA["category"],
        condition=LISTING_DATA["condition"],
        city=LISTING_DATA["city"],
        description=LISTING_DATA["description"],
        price=LISTING_DATA["price"]
    )
    listing_data = response.json()
    yield listing_data
    delete_listing_client.delete_listing(auth_token, listing_data["id"])


@pytest.fixture
def second_user_token(signup_client, signin_client):
    email = generate_email()
    password = "Test1234!"
    signup_client.sign_up(email, password, password)
    response = signin_client.sign_in(email, password)
    return response.json()["token"]["access_token"]


@pytest.fixture
def listing_for_delete(listing_client, auth_token):
    response = listing_client.create_listing(
        token=auth_token,
        name=LISTING_DATA["name"],
        category=LISTING_DATA["category"],
        condition=LISTING_DATA["condition"],
        city=LISTING_DATA["city"],
        description=LISTING_DATA["description"],
        price=LISTING_DATA["price"]
    )
    return response.json()


