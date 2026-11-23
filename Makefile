# OpenLoad UI (Reflex) — one command per intent.
#
# Requires GNU make. On Windows without make, use the PowerShell equivalents in
# README.md — this file is the canonical list of what those commands must do.

.PHONY: help install verify test lint fmt lock generate check-generated run build docker

help:
	@echo "make install  - install runtime + development dependencies"
	@echo "make verify   - lint, import check, and test"
	@echo "make test     - run the test suite"
	@echo "make lint     - ruff check + format check (no writes)"
	@echo "make fmt      - ruff autofix + format"
	@echo "make lock     - regenerate hashed Python dependency locks"
	@echo "make generate  - generate transport models from the pinned core contract"
	@echo "make check-generated - fail when generated transport models are stale"
	@echo "make run      - run the Reflex dev server (honours BACKEND_URL)"
	@echo "make build    - build the container image locally"
	@echo "make docker   - run against the sibling openload-core compose project"

install:
	pip install --require-hashes -r requirements-dev.txt

lock:
	pip-compile --upgrade --generate-hashes --allow-unsafe requirements.in --output-file requirements.txt
	pip-compile --upgrade --generate-hashes --allow-unsafe requirements-dev.in --output-file requirements-dev.txt

generate:
	python scripts/generate_models.py

check-generated:
	python scripts/generate_models.py --check

verify: lint check-generated
	python -c "import openload, openload.pages, openload.states"
	pytest -q

test:
	pytest -q

lint:
	ruff check .
	ruff format --check .

fmt:
	ruff check --fix .
	ruff format .

run:
	reflex run

build:
	docker build -t openload-ui-reflex:local .

docker:
	docker compose -f ../openload-core/docker-compose.yaml -f ../openload-core/docker-compose.dev.yaml up -d --build
