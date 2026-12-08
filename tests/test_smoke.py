"""
Smoke-тест - короткая проверка, что приложение запускается и его основные функции работают.

Допустим, все Python-тесты зеленые, а в Dockerfile указали неверный путь к приложению или опубликовали другой порт.
TestClient такого сбоя не увидит.
"""
import requests

base_url = 'http://localhost:8000'  # предполагаем, что сервис в контейнере запущен на 8000 порту


def test_ping():
    url = f'{base_url}/ping'  # http://localhost:8000/ping
    response = requests.get(url)

    assert response.status_code == 200
    data = response.json()

    assert data['message'] == 'pong'


def test_api_in_docker():
    url = f'{base_url}/analyze'
    payload = {'text': 'hello world hello', 'top_n': 2}
    response = requests.post(url, json=payload)

    assert response.status_code == 200
    data = response.json()

    assert data['words'] == 3
    assert ['hello', 2] in data['top_words']


def test_analyze_empty_text():
    url = f'{base_url}/analyze'
    payload = {'text': '', 'top_n': 3}
    response = requests.post(url, json=payload)

    assert response.status_code == 200
    data = response.json()

    assert data['words'] == 0
    assert data['top_words'] == []
