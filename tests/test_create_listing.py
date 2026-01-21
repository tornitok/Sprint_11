from utils.test_data import LISTING_DATA
from api.schemas.create_listing_schemas import CreateListingResponse


class TestCreateListing:

    def test_create_listing_success(self, created_listing):
        listing_response = CreateListingResponse(**created_listing)
        assert listing_response.name == LISTING_DATA["name"]
        assert listing_response.category == LISTING_DATA["category"]
        assert listing_response.condition == LISTING_DATA["condition"]
        assert listing_response.city == LISTING_DATA["city"]
        assert listing_response.price == LISTING_DATA["price"]

