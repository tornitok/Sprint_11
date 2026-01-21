from requests import Session
from api.http_client import HTTPClient


class DeleteListing(HTTPClient):

    def __init__(self, session: Session, endpoint: str) -> None:
        super().__init__(session, endpoint)

    def delete_listing(self, token: str, listing_id: int):
        headers = {
            "Authorization": f"Bearer {token}"
        }
        url = f"{self.endpoint}/{listing_id}"
        response = self.delete(url, headers=headers)
        return response

