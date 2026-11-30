---
name: gortex-3-dirs-miles-to-kilometers-value
description: "Work in the . +3 dirs · miles_to_kilometers_value area — 18 symbols across 6 files (89% cohesion)"
---

# . +3 dirs · miles_to_kilometers_value

18 symbols | 6 files | 89% cohesion

## When to Use

Use this skill when working on files in:
- ``
- `app/core/exceptions.py`
- `app/mcp/mcp_tools/conversion.py`
- `app/mcp/mcp_tools/miles_to_km.py`
- `external-call::stdlib:pytest`
- `tests/mcp/test_validation_exception.py`

## Key Files

| File | Symbols |
|------|---------|
| `` | math, isinf, isnan |
| `app/core/exceptions.py` | ValidationError, message, __init__ |
| `app/mcp/mcp_tools/conversion.py` | miles_to_kilometers_converter, miles |
| `app/mcp/mcp_tools/miles_to_km.py` | miles, miles_to_kilometers_value |
| `external-call::stdlib:pytest` | pytest |
| `tests/mcp/test_validation_exception.py` | test_negative_miles_raises_validation_error, test_known_conversion, test_http_exception_not_raised, test_none_miles_raises_validation_error, test_valid_miles_returns_float, ... |

## How to Explore

```
analyze(operation:"communities", id:"community-75")
explore(operation:"context", task:"understand . +3 dirs · miles_to_kilometers_value", format:"gcx")
```

_`format: "gcx"` returns the [GCX1 compact wire format](../../docs/wire-format.md) — round-trippable, ~27% fewer tokens than JSON. Drop it for JSON output; agents using `@gortex/wire` or the Go `github.com/gortexhq/gcx-go` package decode either._
