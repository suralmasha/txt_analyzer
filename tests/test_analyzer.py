from txt_analyzer import analyze_text, Params


def test_analyze_text_empty():
    result = analyze_text(Params(text='', top_n=2))
    assert result.words == 0
    assert result.chars == 0
    assert result.top_words == []
    assert result.language == 'undefined'


def test_analyze_text_basic():  # mock_detect
    text = 'hello world hello'
    result = analyze_text(Params(text=text, top_n=2))

    assert result.words == 3
    assert result.chars == len(text)

    # assert ('hello', 2) in result.top_words
    # assert ('world', 1) in result.top_words
    # проверяет содержимое, порядок и отсутствие лишних элементов
    assert result.top_words == [('hello', 2), ('world', 1)]

    assert result.language == 'en'
    # функция вызывает настоящий langdetect.detect(),
    # поэтому проверка result.language == 'en' зависит еще и от того,
    # как библиотека распознала язык конкретной фразы
    # -> необходима подмена зависимости - langdetect.detect
    # подменить зависимость = на время теста поставить на ее место другую функцию с заранее известным поведением

def test_analyze_text_uses_detected_language(monkeypatch):
    def fake_detect(text):
        return 'bla-bla-bla'

    monkeypatch.setattr('txt_analyzer.analyzer.detect', fake_detect)
    # `monkeypatch` - готовая фикстура pytest: указываем ее имя в параметрах теста, pytest сам передает объект
    # `setattr` временно меняет атрибут, а после теста pytest восстанавливает исходное значение
    # 'txt_analyzer.analyzer.detect' - место, где анализатор ищет функцию при вызове
    # В analyzer.py: `from langdetect import detect` - в этом модуле уже есть собственное имя `detect` - его и подменяем
    # Документация "где подменять зависимости" - https://docs.python.org/3/library/unittest.mock.html#where-to-patch

    text = 'hello world hello'
    result = analyze_text(Params(text=text, top_n=2))

    assert result.language == 'bla-bla-bla'
    # Мы зафиксировали, что детектор отвечает `bla-bla-bla`
    # А проверяем, правильно ли НАШ код распорядился этим ответом

