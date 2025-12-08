# базовый образ
FROM python:3.13-slim

# рабочая директория
WORKDIR /text_analyzer

# Устанавливаем Poetry
# `--no-cache-dir` - запрещает pip хранить кэш пакетов внутри образа, чтобы уменьшить итоговый размер образа
RUN pip install --no-cache-dir poetry==2.2.0

# Копируем конфигурацию проекта в текущую рабочую директорию (`./`)
COPY pyproject.toml poetry.lock ./

# Отключаем создание виртуального окружения внутри контейнера - без этого uvicorn не будет работать
# По умолчанию Poetry создает virtualenvs, и тогда зависимости ставятся НЕ в системный Python
# В Docker-контейнере это вредно:
#   - uvicorn, запущенный через CMD, использует системный python, и не увидит пакеты из .venv
#   - контейнер - уже изолированная среда, поэтому отдельный venv внутри него не нужен
RUN poetry config virtualenvs.create false

# Устанавливаем зависимости и удаляем служебные файлы
# `--no-interaction` - отключает интерактивные подсказки/ввод; важно в Docker, чтобы команда не зависла, ожидая ответа
# `--without test,dev` - исключает группы зависимостей с именами `test` и `dev`
# `rm -rf ~/.cache/pypoetry/` - после установки удаляем кэш poetry, чтобы уменьшить размер образа
RUN poetry install --no-interaction --without dev,test && \
    rm -rf ~/.cache/pypoetry/

# Копируем исходный код проекта
# - берем локальную папку `src`
# - кладём ее в директорию контейнера `/text_analyzer` (т.е. рядом с `pyproject.toml`)
# Такой путь выбран, потому что:
# - WORKDIR уже `/text_analyzer`
# - `main.py` будет доступен как "main:app" относительно этой директории
COPY ./src /text_analyzer

# Запуск API в Docker делают через `uvicorn` (`fastapi run` - это локальная команда разработчика, аналогичная `uvicorn`)
# Uvicorn ищет модуль `main.py` в WORKDIR (`/text_analyzer`), поэтому путь "main:app" корректен
CMD ["uvicorn", "main:app", "--host", "0.0.0.0",  "--port", "8080"]
