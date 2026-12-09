.PHONY: install test lint run docker

install:
	python -m pip install -e ".[dev]"

test:
	pytest

lint:
	ruff check .

run:
	uvicorn backend.app.main:app --reload

docker:
	docker compose up --build
