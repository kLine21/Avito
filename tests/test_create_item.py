# tests/test_create_item.py
import pytest


class TestCreateItem:
    def test_create_item_success(self, api_client, sample_item_data):
        response = api_client.create_item(
            sample_item_data["seller_id"],
            sample_item_data["name"],
            sample_item_data["price"], 
            sample_item_data["statistics"]
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert "Сохранили объявление" in data["status"]
    
    def test_create_item_missing_statistics(self, api_client):
        response = api_client.create_item(
            seller_id=123457,
            name="Item without stats", 
            price=2000
        )
        assert response.status_code == 400
    
    @pytest.mark.parametrize("seller_id", [0])
    def test_create_item_invalid_seller_id(self, api_client, seller_id):
        response = api_client.create_item(
            seller_id=seller_id,
            name="Test Item",
            price=1000,
            statistics={"likes": 1, "viewCount": 1, "contacts": 1}
        )
        assert response.status_code == 400
    
    @pytest.mark.parametrize("seller_id", [11111, 1000000, 123456])
    def test_create_item_valid_seller_id(self, api_client, seller_id):
        response = api_client.create_item(
            seller_id=seller_id,
            name="Test Item",
            price=1000,
            statistics={"likes": 1, "viewCount": 1, "contacts": 1}
        )
        assert response.status_code == 200
    
    def test_create_item_zero_price(self, api_client):
        response = api_client.create_item(
            seller_id=123458,
            name="Test Item", 
            price=0,
            statistics={"likes": 1, "viewCount": 1, "contacts": 1}
        )
        assert response.status_code == 400