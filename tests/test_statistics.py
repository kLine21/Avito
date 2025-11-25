# tests/test_statistics.py
import pytest


class TestStatistics:
    def test_get_statistics_existing_item(self, api_client, created_item_id):
        response = api_client.get_statistics(created_item_id)
        assert response.status_code != 400
    
    def test_get_statistics_nonexistent_item(self, api_client):
        response = api_client.get_statistics("nonexistent-id-12345")
        assert response.status_code == 400
    
    def test_get_statistics_v2(self, api_client, created_item_id):
        response = api_client.get_statistics(created_item_id, version="2")
        assert response.status_code != 400
    
    def test_get_statistics_different_versions(self, api_client):
        create_response = api_client.create_item(
            123461,
            "Stats Test Item",
            1500,
            {"likes": 5, "viewCount": 50, "contacts": 2}
        )
        
        if create_response.status_code == 200:
            item_id = api_client._extract_item_id(create_response)
            
            try:
                response_v1 = api_client.get_statistics(item_id, version="1")
                response_v2 = api_client.get_statistics(item_id, version="2")
                
                assert response_v1.status_code != 400
                assert response_v2.status_code != 400
            finally:
                api_client.delete_item(item_id)