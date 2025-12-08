from txt_analyzer import analyze_text, Params


def test_analyze_text_basic():
    text = 'hello world hello'
    result = analyze_text(Params(text=text, top_n=2))

    assert result.words == 3
    assert result.chars == len(text)
    assert ('hello', 2) in result.top_words
    assert ('world', 1) in result.top_words
    assert result.language == 'en'


def test_analyze_text_empty():
    result = analyze_text(Params(text='', top_n=2))
    assert result.words == 0
    assert result.chars == 0
    assert result.top_words == []
