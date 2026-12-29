@default:
    just --list

@dev:
    uv run uvicorn board_api.main:app --reload --log-config log_conf.yaml

@prod:
    uv run uvicorn board_api.main:app --log-config log_conf_prod.yaml

@lint:
    uv run ruff check --fix

@format:
    uv run ruff format