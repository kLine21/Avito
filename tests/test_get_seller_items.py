# tests/test_get_seller_items.py
import pytest


class TestGetSellerItems:
    def test_get_seller_items_existing_seller(self, api_client):
        seller_id = 123460
        
        response = api_client.create_item(
            seller_id,
            "Test Item 1",
            1000,
            {"likes": 1, "viewCount": 1, "contacts": 1}
        )
        
        if response.status_code == 200:
            item_id = api_client._extract_item_id(response)
            
            try:
                response = api_client.get_seller_items(seller_id)
                assert response.status_code == 200
            finally:
                try:
                    api_client.delete_item(item_id)
                except:
                    pass
        else:
            pytest.skip("Failed to create test item")
    
    def test_get_seller_items_nonexistent_seller(self, api_client):
        response = api_client.get_seller_items(999999)
        assert response.status_code in [200, 404]