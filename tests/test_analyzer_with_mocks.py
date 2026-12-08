"""
Mock - класс из библиотеки unittest.mock, который подменяет зависимость.
        Pytest вызывает Mock для тестов, запросивших его по имени.
        Он запоминает вызовы и их аргументы, поэтому тест может проверить, КАК функция была вызвана.
        Аргумент return_value задает, что возвращает подмененная функция.
Дока по мокам - https://docs.python.org/3/library/unittest.mock.html#quick-guide

В test_analyzer_with_fixtures.py мы управляли только ответом детектора.
А иногда важно еще и КАК его вызвали. В проекте для этого есть два осмысленных требования:
    - непустой текст должен передаваться детектору в исходном виде
    - для пустой строки определение языка не должно вызываться
"""
import pytest
from unittest.mock import Mock

from txt_analyzer import Params, analyze_text


def test_detector_receives_original_text(monkeypatch):
    detector = Mock(return_value='en')
    monkeypatch.setattr('txt_analyzer.analyzer.detect', detector)

    text = 'Hello WORLD'
    result = analyze_text(Params(text=text, top_n=2))

    detector.assert_called_once_with(text)  # исходный текст (до `.lower()`)
    assert result.language == 'en'


def test_empty_text_skips_language_detection(monkeypatch):
    detector = Mock()
    monkeypatch.setattr('txt_analyzer.analyzer.detect', detector)

    result = analyze_text(Params(text='', top_n=2))

    detector.assert_not_called()
    assert result.language == 'undefined'


# @pytest.fixture
# def mock_detect(monkeypatch):
#     detector = Mock(return_value='en')
#     monkeypatch.setattr('txt_analyzer.analyzer.detect', detector)
#     return detector


# def test_detector_receives_original_text(mock_detect):
#     text = 'Hello WORLD'
#     result = analyze_text(Params(text=text, top_n=2))
#     mock_detect.assert_called_once_with(text)  # исходный текст (до `.lower()`)
#     assert result.language == 'en'
#
#
# def test_empty_text_skips_language_detection(mock_detect):
#     result = analyze_text(Params(text='', top_n=2))
#     mock_detect.assert_not_called()
#     assert result.language == 'undefined'