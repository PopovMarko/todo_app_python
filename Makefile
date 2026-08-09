.PHONY: help sync run db-up db-down db-logs test test-unit test-integration lint format typecheck check migrate revision clean

help:
	@echo "Available targets:"
	@echo "  sync              Install/sync dependencies via uv"
	@echo "  run               Run the FastAPI app locally (uvicorn, reload)"
	@echo "  db-up             Start local Postgres (docker compose)"
	@echo "  db-down           Stop local Postgres"
	@echo "  db-logs           Tail Postgres logs"
	@echo "  test              Run the full test suite"
	@echo "  test-unit         Run only unit tests (no DB, fast)"
	@echo "  test-integration  Run only integration tests (testcontainers, needs Docker)"
	@echo "  lint              Run ruff lint checks"
	@echo "  format            Auto-format code with ruff"
	@echo "  typecheck         Run mypy static type checks"
	@echo "  check             Run lint + typecheck + test (CI-equivalent, local)"
	@echo "  migrate           Apply alembic migrations (upgrade head)"
	@echo "  revision          Autogenerate a new alembic migration (msg=\"...\")"
	@echo "  clean             Remove caches and build artifacts"

sync:
	uv sync

run:
	uv run uvicorn todo_app.main:app --reload

db-up:
	docker compose up -d

db-down:
	docker compose down

db-logs:
	docker compose logs -f db

test:
	uv run pytest

test-unit:
	uv run pytest tests/unit

test-integration:
	uv run pytest tests/integration -m integration

lint:
	uv run ruff check .

format:
	uv run ruff format .

typecheck:
	uv run mypy src

check: lint typecheck test

migrate:
	uv run alembic upgrade head

revision:
	uv run alembic revision --autogenerate -m "$(msg)"

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	rm -rf .pytest_cache .mypy_cache .ruff_cache
