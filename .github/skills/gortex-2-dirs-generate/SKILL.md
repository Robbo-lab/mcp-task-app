---
name: gortex-2-dirs-generate
description: "Work in the . +2 dirs · generate area — 12 symbols across 3 files (70% cohesion)"
---

# . +2 dirs · generate

12 symbols | 3 files | 70% cohesion

## When to Use

Use this skill when working on files in:
- ``
- `app/llm/core/router.py`
- `tests/unit/llm/router/test_router.py`

## Key Files

| File | Symbols |
|------|---------|
| `` | lower |
| `app/llm/core/router.py` | name, register_client, ModelRouter, get_client, request, ... |
| `tests/unit/llm/router/test_router.py` | test_router_generate_success, test_router_registration |

## Entry Points

- `tests/unit/llm/router/test_router.py::test_router_generate_success`
- `tests/unit/llm/router/test_router.py::test_router_registration`

## Connected Communities

- **. +3 dirs · enqueue** (2 cross-edges)
- **. +7 dirs** (1 cross-edges)
- **. +3 dirs · get** (1 cross-edges)

## How to Explore

```
analyze(operation:"communities", id:"community-81")
explore(operation:"context", task:"understand . +2 dirs · generate", format:"gcx")
relations(operation:"usages", target:{symbol:"tests/unit/llm/router/test_router.py::test_router_generate_success"}, format:"gcx")
```

_`format: "gcx"` returns the [GCX1 compact wire format](../../docs/wire-format.md) — round-trippable, ~27% fewer tokens than JSON. Drop it for JSON output; agents using `@gortex/wire` or the Go `github.com/gortexhq/gcx-go` package decode either._
