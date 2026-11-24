# AGENTS.md — openload-ui-reflex

## What this repo is

The OpenLoad web UI (Reflex). It is an **adapter**: one consumer of `openload-core`'s HTTP
contract. A different framework is a *new repository of the same shape*, not a change here.

## What this repo owns

| Path | Contents |
|---|---|
| `openload/pages/**` | one sub-package per page; registered in `pages/__init__.py` |
| `openload/states/**` | `rx.State` subclasses, one per page; registered in `states/__init__.py` |
| `openload/core/api/**` | httpx clients, one per backend resource |
| `openload/core/api/generated/**` | generated Pydantic transport models and contract metadata |
| `openload/core/entities/**`, `openload/shared/models/**` | UI presentation models and client error state |
| `openload/shared/**` | components, constants, translations, utils |
| `rxconfig.py`, `ruff.toml`, `requirements*.txt`, `Dockerfile`, `tests/` | project setup |

## What this repo must NOT contain

- No database access, no SQL, no domain rules that belong to `openload-core`.
- No knowledge of `openload-core` internals — only the HTTP contract.
- Never edit generated output: `.web/`, `.states/`, `__pycache__/`, or `openload/core/api/generated/`.

## The only coupling

`BACKEND_URL` and optional `BACKEND_API_TOKEN`, read in `openload/core/api/_base.py`. Everything else is the REST contract: 27 endpoints under
`/api/v1`, optional bearer authentication, configured CORS origins, and **no websocket to the Go backend** — live progress is HTTP polling.

## Commands

| Intent | Command |
|---|---|
| install | `pip install --require-hashes -r requirements-dev.txt` |
| lock dependencies | `make lock` |
| generate models | `make generate` |
| check generated models | `make check-generated` |
| test | `pytest -q` |
| lint | `ruff check .` and `ruff format --check .` |
| format | `ruff check --fix .` and `ruff format .` |
| run (dev) | `reflex run` |
| build image | `docker build -t openload-ui-reflex:local .` |

`make` wraps exactly these; see `Makefile`.

## Quirks — carried over from the monorepo, do not re-discover these

- Background tasks must call the **sync** httpx clients via `asyncio.to_thread()`.
- A generation counter (`_ar_gen`) stops stale polling loops when auto-refresh is toggled.
- `datetime.fromisoformat` on Python < 3.11 cannot parse nanosecond RFC3339 timestamps;
  `_fmt_dt()` in `app_info_state.py` strips sub-microsecond digits before parsing.
- No node/bun on the development machine → `reflex compile` only runs inside Docker.
- ruff isort config uses `lines-between-types = 1`: a blank line is required between an
  `import x` block and a `from y import z` block.
- Python 3.14 is the standard local, CI, and container runtime.
- Reflex 0.11 enforces same-origin browser requests in production. Keep single-port
  production mode and leave `deploy_url` unset unless the public frontend origin differs.
- Add every new visible English string to `openload/shared/i18n_ru.py`. `base_page` applies the
  translations reactively. Do not translate component values, routes, or backend identifiers.

## Before opening a PR

Run `make verify`. It checks generated models, Ruff formatting, imports, and pytest.
