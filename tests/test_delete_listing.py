class TestDeleteListing:

    def test_delete_listing_success(self, delete_listing_client, auth_token, listing_for_delete):
        listing_id = listing_for_delete["id"]

        response = delete_listing_client.delete_listing(auth_token, listing_id)

        assert response.status_code == 200

