# tests/conftest.py
import pytest
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from helpers.api_client import ApiClient


@pytest.fixture
def api_client():
    return ApiClient()


@pytest.fixture
def sample_item_data():
    return {
        "seller_id": 123456,
        "name": "Test Item", 
        "price": 1000,
        "statistics": {
            "likes": 10,
            "viewCount": 100,
            "contacts": 5
        }
    }


@pytest.fixture
def created_item_id(api_client):
    response = api_client.create_item(
        seller_id=123459,
        name="Test Item",
        price=1000,
        statistics={"likes": 1, "viewCount": 1, "contacts": 1}
    )
    
    if response.status_code == 200:
        item_id = api_client._extract_item_id(response)
        yield item_id
        try:
            api_client.delete_item(item_id)
        except:
            pass
    else:
        pytest.skip("Failed to create test item")