# OpenLoad UI (Reflex) — one command per intent.
#
# Requires GNU make. On Windows without make, use the PowerShell equivalents in
# README.md — this file is the canonical list of what those commands must do.

.PHONY: help install test lint fmt run build docker

help:
	@echo "make install  - install runtime + development dependencies"
	@echo "make test     - run the test suite"
	@echo "make lint     - ruff check + format check (no writes)"
	@echo "make fmt      - ruff autofix + format"
	@echo "make run      - run the Reflex dev server (honours BACKEND_URL)"
	@echo "make build    - build the container image locally"
	@echo "make docker   - run against the sibling openload-core compose project"

install:
	pip install -r requirements-dev.txt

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
	docker compose -f ../openload-core/deployment/docker-compose.yaml -f ../openload-core/deployment/ui.reflex.yaml up -d --build
