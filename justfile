@default:
    just --list

@dev:
    uv run uvicorn board_api.main:app --reload

@lint:
    uv run ruff check --fix

@format:
    uv run ruff format