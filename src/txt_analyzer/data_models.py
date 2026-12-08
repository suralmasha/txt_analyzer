from pydantic import BaseModel


class Params(BaseModel):
    """Request parameters."""

    text: str
    top_n: int


class Response(BaseModel):
    """Analysis result."""

    words: int
    chars: int
    top_words: list[tuple[str, int]]
    language: str
