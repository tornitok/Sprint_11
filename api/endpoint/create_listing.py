from requests import Session
from api.http_client import HTTPClient
from config import URL, Endpoints


class CreateListing(HTTPClient):

    def __init__(self, session: Session, endpoint: str) -> None:
        super().__init__(session, endpoint)

    def create_listing(
        self,
        token: str,
        name: str,
        category: str,
        condition: str,
        city: str,
        description: str,
        price: int
    ):
        headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/json"
        }

        data = {
            "name": name,
            "category": category,
            "condition": condition,
            "city": city,
            "description": description,
            "price": price
        }

        response = self.post_multipart(self.endpoint, headers=headers, data=data)
        return response

    def update_listing(self, token: str, listing_id: int, name: str, category: str, condition: str,
                       city: str, description: str, price: int):
        headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/json"
        }
        data = {
            "name": name,
            "category": category,
            "condition": condition,
            "city": city,
            "description": description,
            "price": price
        }

        url = f"{URL.BASE_URL}{Endpoints.UPDATE_AD}/{listing_id}"
        response = self.patch_multipart(url, headers=headers, data=data)
        return response

