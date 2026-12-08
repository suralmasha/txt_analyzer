"""
pytest сам обнаруживает фикстуры из этого файла, импортировать их в каждый тест не нужно
"""
from unittest.mock import Mock

import pytest


@pytest.fixture
def english_detector(monkeypatch):
    def fake_detect(text):
        return 'en'

    monkeypatch.setattr('txt_analyzer.analyzer.detect', fake_detect)
    # Нет return! Тесту test_analyze_text_ignores_case нужна будет только подготовка, возвращать ничего не нужно

@pytest.fixture
def mock_detect(monkeypatch):
    detector = Mock(return_value='en')
    monkeypatch.setattr('txt_analyzer.analyzer.detect', detector)
    return detector
