from utils.test_data import UPDATED_LISTING_DATA
from api.schemas.update_listing_schemas import UpdateListingResponse


class TestUpdateListing:

    def test_update_listing_success(self, listing_client, auth_token, created_listing):
        listing_id = created_listing["id"]

        response = listing_client.update_listing(
            token=auth_token,
            listing_id=listing_id,
            name=UPDATED_LISTING_DATA["name"],
            category=UPDATED_LISTING_DATA["category"],
            condition=UPDATED_LISTING_DATA["condition"],
            city=UPDATED_LISTING_DATA["city"],
            description=UPDATED_LISTING_DATA["description"],
            price=UPDATED_LISTING_DATA["price"]
        )

        assert response.status_code == 200
        update_response = UpdateListingResponse(**response.json())
        assert update_response.name == UPDATED_LISTING_DATA["name"]
        assert update_response.condition == UPDATED_LISTING_DATA["condition"]
        assert update_response.city == UPDATED_LISTING_DATA["city"]
        assert update_response.price == UPDATED_LISTING_DATA["price"]

    def test_update_listing_by_another_user_returns_error(self, listing_client, created_listing, second_user_token):
        listing_id = created_listing["id"]

        response = listing_client.update_listing(
            token=second_user_token,
            listing_id=listing_id,
            name=UPDATED_LISTING_DATA["name"],
            category=UPDATED_LISTING_DATA["category"],
            condition=UPDATED_LISTING_DATA["condition"],
            city=UPDATED_LISTING_DATA["city"],
            description=UPDATED_LISTING_DATA["description"],
            price=UPDATED_LISTING_DATA["price"]
        )

        assert response.status_code == 401
