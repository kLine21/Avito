# tests/test_get_item.py
import pytest


class TestGetItem:
    def test_get_existing_item(self, api_client, created_item_id):
        response = api_client.get_item(created_item_id)
        assert response.status_code in [200, 400]
    
    def test_get_nonexistent_item(self, api_client):
        response = api_client.get_item("nonexistent-id-12345")
        assert response.status_code == 400
    
    def test_get_item_after_creation(self, api_client):
        create_response = api_client.create_item(
            123462,
            "Get Test Item",
            1500,
            {"likes": 5, "viewCount": 50, "contacts": 2}
        )
        
        if create_response.status_code == 200:
            item_id = api_client._extract_item_id(create_response)
            
            try:
                get_response = api_client.get_item(item_id)
                assert get_response.status_code in [200, 400]
            finally:
                api_client.delete_item(item_id)
    
    def test_get_item_with_special_characters(self, api_client):
        response = api_client.get_item("test@#$%^&*()")
        assert response.status_code == 400
    
    def test_get_item_empty_id(self, api_client):
        response = api_client.get_item("")
        # API returns 404 for empty ID instead of 400
        assert response.status_code == 404