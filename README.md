# openload-ui-reflex

[English](README.md) | [Русский](README.ru.md)

The OpenLoad web UI, built with [Reflex 0.11.0](https://reflex.dev/docs/changelog/upgrading/upgrading-to-0-11/).

This repository is an **adapter**: it is one consumer of the HTTP contract exposed by
[`openload-core`](../openload-core). Nothing else. A different UI framework would be a new
repository of the same shape — `openload-ui-<framework>` — not a change to this one.

## Interface language

The UI defaults to English. Use the **RU** button in the upper-right corner to switch to Russian. Use **EN** to switch back. The browser stores the selection locally.

## The only coupling: `BACKEND_URL`

| | |
|---|---|
| Read in | `openload/core/api/_base.py` |
| Default | `http://openload-backend:8182` |
| Transport | REST only — **no websocket is opened to the Go backend** |
| Auth | optional bearer token through `BACKEND_API_TOKEN` |
| Endpoints used | 27 (`/api/v1/*`) |
| Live progress | HTTP polling of `/api/v1/runs/:id/progress` |

Because the coupling is this narrow, swapping the UI means changing one image reference in
`openload-core/deployment/`, not changing the backend.

## Layout

```
openload/
  pages/        one sub-package per page; registered in pages/__init__.py
  states/       rx.State subclasses, one per page; registered in states/__init__.py
  core/api/     httpx clients plus generated backend transport models
  core/entities/ shared/models/   UI presentation models and client error state
  shared/       components, constants, utils
rxconfig.py     Reflex app config (ports, plugins)
ruff.toml       lint + format rules
tests/          pytest suite
Dockerfile      standalone image; build context is this repository root
```

## Commands

GNU make is the canonical entry point; PowerShell equivalents are given for Windows.

| Intent | make | PowerShell |
|---|---|---|
| Install | `make install` | `pip install --require-hashes -r requirements-dev.txt` |
| Lock dependencies | `make lock` | `pip-compile --allow-unsafe --generate-hashes requirements.in -o requirements.txt` |
| Verify | `make verify` | `ruff check . && ruff format --check . && pytest -q` |
| Test | `make test` | `pytest -q` |
| Lint | `make lint` | `ruff check .` then `ruff format --check .` |
| Format | `make fmt` | `ruff check --fix .` then `ruff format .` |
| Run (dev) | `make run` | `reflex run` |
| Build image | `make build` | `docker build -t openload-ui-reflex:local .` |

### Running against the backend

The UI is meant to run inside the `openload-core` compose project, which is where
`BACKEND_URL=http://openload-backend:8182` resolves. From a checkout where this repository and
`openload-core` are siblings:

```bash
docker compose -f ../openload-core/docker-compose.yaml \
               -f ../openload-core/docker-compose.dev.yaml up -d --build
```

## Notes for contributors

- **Never edit generated output**: `.web/`, `.states/`, `__pycache__/`, or `openload/core/api/generated/`.
  Run `make generate` after updating `OPENLOAD_CORE_REF` to a merged core revision.
- Background tasks must call the **synchronous** httpx clients through
  `asyncio.to_thread()` — this is why the API clients are sync.
- `reflex compile` needs node/bun and therefore runs only inside Docker on machines without
  them. Local verification is `python -m compileall openload`, an import check, `pytest`, `ruff`.
- The image and local development use Python 3.14. Runtime and development dependencies
  are locked with hashes; run `make lock` after changing a `.in` file.
