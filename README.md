Структура проекта
helpers/api_client.py - HTTP клиент для работы с API

tests/test_create_item.py - Тесты создания объявлений

tests/test_get_item.py - Тесты получения объявлений по ID

tests/test_get_seller_items.py - Тесты получения объявлений продавца

tests/test_statistics.py - Тесты статистики

tests/test_delete_item.py - Тесты удаления объявлений

config.py - Настройки подключения

TESTCASES.md - Описание тест-кейсов

Покрытие API
Тесты проверяют все эндпоинты:

POST /api/1/item - Создание объявления

GET /api/1/item/:id - Получение объявления по ID

GET /api/1/:sellerID/item - Получение объявлений продавца

GET /api/1/statistic/:id - Получение статистики

DELETE /api/2/item/:id - Удаление объявления

Особенности тестирования
Проверка валидации входных данных

Тестирование граничных значений

Обработка ошибок API

Очистка тестовых данных после выполнения