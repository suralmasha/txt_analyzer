"""
Интеграционные тесты
    - проверяют, что несколько компонентов системы правильно взаимодействуют и вместе дают ожидаемый результат

Дока по тестированию конкретно FastAPI - https://fastapi.tiangolo.com/tutorial/testing/
"""

import pytest
from fastapi.testclient import TestClient

from main import app

# # Фикстура client с областью действия по умолчанию создает новый клиент для каждого теста
# @pytest.fixture
# def client():
#     with TestClient(app) as test_client:
#         yield test_client  # передай клиент тесту, дождись завершения теста, затем выйди из with и закрой клиент

client = TestClient(app)


def test_ping():
    response = client.get('/ping')

    assert response.status_code == 200
    data = response.json()  # при сериализации искажаются типы данных - tuple -> list

    assert data['message'] == 'pong'


def test_analyze_text_empty():
    response = client.post('/analyze', json={'text': '', 'top_n': 2})

    assert response.status_code == 200
    assert response.json() == {
        'words': 0,
        'chars': 0,
        'top_words': [],
        'language': 'undefined',
    }
    # Один вызов проверяет сразу несколько стыков:
    #   FastAPI находит маршрут,
    #   Pydantic разбирает тело запроса,
    #   обработчик вызывает анализатор,
    #   результат превращается в JSON.
    # TestClient обращается к приложению внутри процесса теста.
    # Запускать uvicorn, Docker или занимать порт для этой проверки не требуется.


def test_analyze_text_basic(mock_detect):
    text = 'hello world hello'
    response = client.post('/analyze', json={'text': text, 'top_n': 2})

    assert response.status_code == 200

    data = response.json()  # при сериализации искажаются типы данных - tuple -> JSON-массив -> list

    assert data['words'] == 3
    assert data['chars'] == len(text)
    assert data['language'] == 'en'

    # Внутри `Response.top_words` лежат кортежи, а в JSON клиент получает массивы
    # Поэтому для функции ожидаем `('hello', 2)`, а после response.json() - `['hello', 2]`
    assert ['hello', 2] in data['top_words']
    assert ['world', 1] in data['top_words']


# @pytest.mark.parametrize(
#     ('payload', 'field'),
#     [
#         ({'top_n': 2}, 'text'),
#         ({'text': 'hello'}, 'top_n'),
#         ({'text': 'hello', 'top_n': 'много'}, 'top_n'),
#     ],
# )
# def test_analyze_rejects_invalid_input(client, payload, field):
#     response = client.post('/analyze', json=payload)
#
#     assert response.status_code == 422
#     errors = response.json()['detail']
#     assert any(error['loc'] == ['body', field] for error in errors)

# сейчас top_n объявлен как int без ограничения gt=0
# Что будет, если передать отрицательное значение?