# tests/test_debug.py
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from helpers.api_client import ApiClient

def test_debug_simple():
    """Простой тест без фикстур"""
    print("🚀 Запуск простого теста...")
    
    api = ApiClient()
    print("✅ ApiClient создан")
    
    # Простой запрос
    response = api.get_item("test-123")
    print(f"✅ API ответило, статус: {response.status_code}")
    print(f"✅ Текст ответа: {response.text}")
    
    assert response.status_code in [200, 404, 400]

def test_debug_create():
    """Тест создания без фикстур"""
    print("🚀 Тест создания...")
    
    api = ApiClient()
    
    response = api.create_item(
        seller_id=123456,
        name="Debug Item",
        price=1000,
        statistics={"likes": 1, "viewCount": 1, "contacts": 1}
    )
    
    print(f"✅ Создание, статус: {response.status_code}")
    print(f"✅ Полный ответ: {response.text}")
    
    if response.status_code == 200:
        item_data = response.json()
        print(f"✅ JSON ответ: {item_data}")
        
        # Смотрим какие поля есть в ответе
        print(f"✅ Ключи в ответе: {list(item_data.keys())}")
        
        # Cleanup - используем правильное поле для ID
        if 'id' in item_data:
            api.delete_item(item_data["id"])
        else:
            print("⚠️ В ответе нет поля 'id', не можем удалить")
    
    assert response.status_code == 200