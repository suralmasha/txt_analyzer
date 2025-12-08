import logging
from collections import Counter

from langdetect import detect

from .data_models import Params, Response

logging.basicConfig(level=logging.INFO, format='%(asctime)s [%(levelname)s] %(message)s')
logger = logging.getLogger(__name__)


def analyze_text(data: Params) -> Response:
    """
    Text analyzer.

    :param data: Input text and Number of top words.
    :return: Dict with text statistics:
                - word_count,
                - char_count,
                - top_words,
                - language.
    """
    chars = len(data.text)
    words = data.text.lower().split()
    word_count = len(words)
    top_words = Counter(words).most_common(data.top_n)

    if data.text:
        language = detect(data.text)
        logger.info(f'Language defined: {language}')
    else:
        language = 'undefined'
        logger.warning('Cannot define language for empty string. Defaults to `undefined`')

    return Response(words=word_count, chars=chars, top_words=top_words, language=language)
