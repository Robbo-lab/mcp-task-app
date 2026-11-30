---
name: gortex-3-dirs-health
description: "Work in the . +3 dirs · health area — 16 symbols across 4 files (85% cohesion)"
---

# . +3 dirs · health

16 symbols | 4 files | 85% cohesion

## When to Use

Use this skill when working on files in:
- ``
- `app/routes/route_system.py`
- `app/utils/response_helper.py`
- `tests/unit/test_response_helper.py`

## Key Files

| File | Symbols |
|------|---------|
| `` | time, isoformat, platform, python_version, time, ... |
| `app/routes/route_system.py` | health, root |
| `app/utils/response_helper.py` | data, build_success_response |
| `tests/unit/test_response_helper.py` | test_build_success_response_has_ok_true, test_build_success_response_contains_data, test_build_success_response_with_empty_data |

## Entry Points

- `app/routes/route_system.py::health`

## Connected Communities

- **. +3 dirs · enqueue** (1 cross-edges)

## How to Explore

```
analyze(operation:"communities", id:"community-51")
explore(operation:"context", task:"understand . +3 dirs · health", format:"gcx")
relations(operation:"usages", target:{symbol:"app/routes/route_system.py::health"}, format:"gcx")
```

_`format: "gcx"` returns the [GCX1 compact wire format](../../docs/wire-format.md) — round-trippable, ~27% fewer tokens than JSON. Drop it for JSON output; agents using `@gortex/wire` or the Go `github.com/gortexhq/gcx-go` package decode either._
