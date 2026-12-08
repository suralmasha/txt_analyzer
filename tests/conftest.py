"""
pytest сам обнаруживает фикстуры из этого файла, импортировать их в каждый тест не нужно
"""
from unittest.mock import Mock

from fastapi.testclient import TestClient
import pytest

from main import app


@pytest.fixture
def english_detector(monkeypatch):
    def fake_detect(text):
        return 'en'

    monkeypatch.setattr('txt_analyzer.analyzer.detect', fake_detect)
    # Нет return! Тесту test_analyze_text_ignores_case нужна будет только подготовка, возвращать ничего не нужно


# Фикстура с таким же смыслом, но круче
@pytest.fixture
def mock_detect(monkeypatch):
    detector = Mock(return_value='en')
    monkeypatch.setattr('txt_analyzer.analyzer.detect', detector)
    return detector


# Фикстура client с областью действия по умолчанию создает новый клиент для каждого теста
@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client  # передай клиент тесту, дождись завершения теста, затем выйди из with и закрой клиент
