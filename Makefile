sync:  # приводит окружение в соответствие с pyproject.toml и uv.lock (не меняет uv.lock)
	uv sync --all-groups

lint:
	poetry run ruff check --fix
format:
	poetry run ruff format

test:
	uv run --group test pytest -vv
test-unit:
	uv run --group test pytest tests/test_analyzer.py
test-api:
	uv run --group test pytest tests/test_api.py -vv

api:
	uv run uvicorn src.main:app
api-dev:
	uv run uvicorn src.main:app --reload

image:
	docker build -t text-analyzer:1.0.0 .
up:
	docker run -d -p 8000:8000 --name text-analyzer-container text-analyzer:1.0.0
log:
	docker logs -f text-analyzer-container
stop:
	docker stop text-analyzer-container
rm:
	docker rm text-analyzer-container
ps:
	docker ps
images:
	docker image ls
