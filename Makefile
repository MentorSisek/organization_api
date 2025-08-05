include .env

pytest:
	uv run pytest

generate_api_key:
	python3 src/tools/generate_api_key.py

migrate:
	docker compose run --rm app uv run alembic revision --autogenerate

migrateup:
	docker compose run --rm app uv run alembic upgrade head

mock:
	docker compose run --rm app uv run python -m src.tools.mock

db:
	docker compose exec -it postgres psql -h localhost -U ${POSTGRES_USER} -d ${POSTGRES_DB}

up:
	docker compose up -d --build && docker compose logs -f app
