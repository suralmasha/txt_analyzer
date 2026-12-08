from collections import Counter

from langdetect import detect

from .data_models import Params, Response


def analyze_text(params: Params) -> Response:
    """
    Text analyzer.

    :param params: Input text and number of top words.
    :return: Text statistics:
                - word_count,
                - char_count,
                - top_words,
                - language.
    """
    chars = len(params.text)
    words = params.text.lower().split()
    word_count = len(words)
    top_words = Counter(words).most_common(params.top_n)

    if params.text:
        language = detect(params.text)
    else:
        language = 'undefined'
    language = _detect_language(params.text) if words else 'undefined'

    return Response(words=word_count, chars=chars, top_words=top_words, language=language)
