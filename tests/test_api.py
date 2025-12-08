from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_ping():
    response = client.get('/ping')

    assert response.status_code == 200
    data = response.json()  # при сериализации искажаются типы данных - tuple -> list

    assert data['message'] == 'pong'


def test_analyze_text_basic():
    text = 'hello world hello'
    response = client.post('/analyze', json={'text': text, 'top_n': 2})

    assert response.status_code == 200

    data = response.json()  # {}

    assert data['words'] == 3
    assert data['chars'] == len(text)
    assert ['hello', 2] in data['top_words']
    assert ['world', 1] in data['top_words']
    assert data['language'] == 'en'


def test_analyze_text_empty():
    response = client.post('/analyze', json={'text': '', 'top_n': 2})

    assert response.status_code == 200

    data = response.json()
    
    assert data['words'] == 0
    assert data['chars'] == 0
    assert data['top_words'] == []
