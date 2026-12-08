from pydantic import BaseModel


class Params(BaseModel):
    """Здесь должно быть краткое описание модели данных"""

    text: str
    top_n: int


class Response(BaseModel):
    """Здесь должно быть краткое описание модели данных"""

    words: int
    chars: int
    top_words: list[tuple[str, int]]
    language: str
