from pydantic import BaseModel


class Params(BaseModel):
    """..."""

    text: str
    top_n: int


class Response(BaseModel):
    """..."""

    words: int
    chars: int
    top_words: list[tuple[str, int]]
    language: str
