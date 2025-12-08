import logging

from fastapi import FastAPI

from txt_analyzer import Params, Response, analyze_text

logging.basicConfig(level=logging.INFO, format='%(asctime)s [%(levelname)s] %(message)s')
logger = logging.getLogger(__name__)

app = FastAPI()


@app.get('/')
async def root() -> dict[str, str]:
    """Корневой."""
    return {'message': 'hello'}


@app.get('/ping')
async def ping() -> dict[str, str]:
    """Эндпоинт для проверки доступности сервиса."""
    return {'message': 'pong'}


@app.post('/analyze')
async def analyze(data: Params) -> Response:
    """Эндпоинт для анализа текста."""
    logger.info(f'Got request with params: {data.model_dump()}')
    return analyze_text(data)
