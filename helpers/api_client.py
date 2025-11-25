# helpers/api_client.py
import requests

BASE_URL = "https://qa-internship.avito.com"
API_VERSION_1 = "1"
API_VERSION_2 = "2"


class ApiClient:
    def __init__(self):
        self.base_url = BASE_URL
        self.session = requests.Session()
        self.session.headers.update({
            'Accept': 'application/json',
            'Content-Type': 'application/json'
        })
    
    def _extract_item_id(self, response):
        if response.status_code == 200:
            data = response.json()
            status_text = data.get("status", "")
            if " - " in status_text:
                return status_text.split(" - ")[1]
        return None
    
    def create_item(self, seller_id, name, price, statistics=None):
        url = f"{self.base_url}/api/{API_VERSION_1}/item"
        
        payload = {
            "sellerID": seller_id,
            "name": name,
            "price": price
        }
        
        if statistics:
            payload["statistics"] = statistics
            
        return self.session.post(url, json=payload)
    
    def get_item(self, item_id):
        url = f"{self.base_url}/api/{API_VERSION_1}/item/{item_id}"
        return self.session.get(url)
    
    def get_seller_items(self, seller_id):
        url = f"{self.base_url}/api/{API_VERSION_1}/{seller_id}/item"
        return self.session.get(url)
    
    def get_statistics(self, item_id, version=API_VERSION_1):
        url = f"{self.base_url}/api/{version}/statistic/{item_id}"
        return self.session.get(url)
    
    def delete_item(self, item_id):
        url = f"{self.base_url}/api/{API_VERSION_2}/item/{item_id}"
        return self.session.delete(url)