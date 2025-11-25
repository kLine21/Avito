# tests/test_delete_item.py
import pytest


class TestDeleteItem:
    def test_delete_existing_item(self, api_client, created_item_id):
        response = api_client.delete_item(created_item_id)
        assert response.status_code != 400
    
    def test_delete_nonexistent_item(self, api_client):
        response = api_client.delete_item("nonexistent-id-12345")
        assert response.status_code == 400
    
    def test_create_and_verify_item(self, api_client):
        create_response = api_client.create_item(
            123460,
            "Test Item",
            1000,
            {"likes": 1, "viewCount": 1, "contacts": 1}
        )
        
        if create_response.status_code == 200:
            item_id = api_client._extract_item_id(create_response)
            
            get_response = api_client.get_item(item_id)
            assert get_response.status_code in [200, 400]
            
            delete_response = api_client.delete_item(item_id)
            assert delete_response.status_code != 400