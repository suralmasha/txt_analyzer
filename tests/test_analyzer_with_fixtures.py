"""
Фикстура - функция подготовки, которую pytest вызывает для тестов, запросивших ее по имени.
            Она может вернуть объект, подготовить данные или временно настроить окружение теста.
            Это то, что pytest готовит для теста по его запросу.
Дока - https://docs.pytest.org/en/stable/how-to/fixtures.html

`monkeypatch` - встроенная фикстура pytest, которая устанавливает и затем отменяет подмену.
Подмена функции - лишь один из вариантов фикстуры.

Другие встроенные фикстуры pytest:
    - `tmp_path` - Функция читает или записывает файл. Тест получает временную папку и может создать в ней, например, input.txt или тестовую SQLite-базу
    - `capsys` - CLI выводит результат через print(). Тест может прочитать вывод через capsys.readouterr().out и проверить его
c   - `caplog` - Нужно проверить, что при обработке ошибки приложение записало предупреждение через стандартный модуль logging
"""

import pytest

from txt_analyzer import Params, analyze_text


# @pytest.fixture
# def english_detector(monkeypatch):
#     def fake_detect(text):
#         return 'en'
#
#     monkeypatch.setattr('txt_analyzer.analyzer.detect', fake_detect)
#     # Нет return! Тесту test_analyze_text_ignores_case нужна будет только подготовка, возвращать ничего не нужно


def test_analyze_text_ignores_case(english_detector):
    # Pytest видит аргумент `english_detector` у теста.
    # Находит фикстуру с таким именем и выполняет ее. Сама фикстура запрашивает встроенную `monkeypatch`.
    # Запускает тест с уже подмененным детектором.
    # После теста восстанавливает настоящий `detect`.
    result = analyze_text(Params(text='Hello hello HELLO', top_n=1))

    assert result.top_words == [('hello', 3)]


# Дока про параметризацию - https://docs.pytest.org/en/stable/how-to/parametrize.html
@pytest.mark.parametrize(
    ('top_n', 'expected'),
    [
        (1, [('cat', 3)]),
        (2, [('cat', 3), ('dog', 2)]),
        (10, [('cat', 3), ('dog', 2), ('fish', 1)]),
    ],
    ids=['one-word', 'two-words', 'excess-limit'],  # для отчета pytest
)
def test_top_words_limit(top_n, expected, english_detector):
    text = 'cat dog cat fish dog cat'

    result = analyze_text(Params(text=text, top_n=top_n))

    assert result.top_words == expected