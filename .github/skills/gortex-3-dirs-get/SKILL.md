---
name: gortex-3-dirs-get
description: "Work in the . +3 dirs · get area — 28 symbols across 11 files (84% cohesion)"
---

# . +3 dirs · get

28 symbols | 11 files | 84% cohesion

## When to Use

Use this skill when working on files in:
- ``
- `app/routes/route_llm.py`
- `external-call::dep:app.security.rate_limit`
- `external-call::dep:fastapi.FastAPI`
- `external-call::dep:fastapi.testclient.TestClient`
- `external-call::dep:httpx.ASGITransport`
- `external-call::dep:httpx.AsyncClient`
- `tests/mcp/test_health.py`
- `tests/mcp/test_rate_limit.py`
- `tests/mcp/test_root.py`
- `tests/unit/llm/router/test_routes.py`

## Key Files

| File | Symbols |
|------|---------|
| `` | get, unittest.mock.patch, patch |
| `app/routes/route_llm.py` | router |
| `external-call::dep:app.security.rate_limit` | app.security.rate_limit |
| `external-call::dep:fastapi.FastAPI` | fastapi.FastAPI |
| `external-call::dep:fastapi.testclient.TestClient` | fastapi.testclient.TestClient |
| `external-call::dep:httpx.ASGITransport` | httpx.ASGITransport |
| `external-call::dep:httpx.AsyncClient` | httpx.AsyncClient |
| `tests/mcp/test_health.py` | http_client, base_url, test_server_health |
| `tests/mcp/test_rate_limit.py` | monkeypatch, test_rate_limit_integrates_with_api, monkeypatch, test_rate_limit_blocks_after_limit |
| `tests/mcp/test_root.py` | test_root, http_client, base_url |
| `tests/unit/llm/router/test_routes.py` | test_route_get_job_status, app, app, app, app, ... |

## Entry Points

- `tests/mcp/test_rate_limit.py::test_rate_limit_blocks_after_limit`
- `tests/mcp/test_rate_limit.py::test_rate_limit_integrates_with_api`
- `tests/unit/llm/router/test_routes.py::test_route_generate_sync`
- `tests/unit/llm/router/test_routes.py::test_route_get_job_status`

## Connected Communities

- **. +3 dirs · enqueue** (1 cross-edges)

## How to Explore

```
analyze(operation:"communities", id:"community-82")
explore(operation:"context", task:"understand . +3 dirs · get", format:"gcx")
relations(operation:"usages", target:{symbol:"tests/mcp/test_rate_limit.py::test_rate_limit_blocks_after_limit"}, format:"gcx")
```

_`format: "gcx"` returns the [GCX1 compact wire format](../../docs/wire-format.md) — round-trippable, ~27% fewer tokens than JSON. Drop it for JSON output; agents using `@gortex/wire` or the Go `github.com/gortexhq/gcx-go` package decode either._
