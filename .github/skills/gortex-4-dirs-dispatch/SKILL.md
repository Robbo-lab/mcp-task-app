---
name: gortex-4-dirs-dispatch
description: "Work in the . +4 dirs · dispatch area — 27 symbols across 7 files (92% cohesion)"
---

# . +4 dirs · dispatch

27 symbols | 7 files | 92% cohesion

## When to Use

Use this skill when working on files in:
- ``
- `app/security/rate_limit.py`
- `external-call::dep:fastapi.Response`
- `external-call::dep:starlette.responses.Response`
- `tests/llm/gemini/test_client.py`
- `tests/llm/openai/test_client.py`
- `tests/mcp/test_rate_limit.py`

## Key Files

| File | Symbols |
|------|---------|
| `` | cast, run, typing.cast, items, SimpleNamespace, ... |
| `app/security/rate_limit.py` | current_time, request, RateLimitMiddleware, clear_expired_requests, dispatch, ... |
| `external-call::dep:fastapi.Response` | fastapi.Response |
| `external-call::dep:starlette.responses.Response` | starlette.responses.Response |
| `tests/llm/gemini/test_client.py` | mock_aiter_sse |
| `tests/llm/openai/test_client.py` | MockSSEEvent, mock_aiter_sse |
| `tests/mcp/test_rate_limit.py` | _send, call_next, _scope, _request, _receive, ... |

## Connected Communities

- **. +6 dirs** (1 cross-edges)
- **. +3 dirs · health** (1 cross-edges)

## How to Explore

```
analyze(operation:"communities", id:"community-70")
explore(operation:"context", task:"understand . +4 dirs · dispatch", format:"gcx")
```

_`format: "gcx"` returns the [GCX1 compact wire format](../../docs/wire-format.md) — round-trippable, ~27% fewer tokens than JSON. Drop it for JSON output; agents using `@gortex/wire` or the Go `github.com/gortexhq/gcx-go` package decode either._
