init:
	poetry install

ruff-fix:
	poetry run ruff check --fix
ruff-format:
	poetry run ruff format

test:
	poetry run pytest -vv
test-unit:
	poetry run pytest tests/test_analyzer.py
test-api:
	poetry run pytest tests/test_api.py -vv
test-api-docker:
	poetry run pytest tests/test_api_docker.py -vv

api:
	poetry run uvicorn src.main:app
api-dev:
	poetry run uvicorn src.main:app --reload

image:
	docker build -t text-analyzer .
container:
	docker run -p 8080:8080 -d --name text-analyzer text-analyzer
log:
	docker logs -f text-analyzer
stop:
	docker stop text-analyzer

