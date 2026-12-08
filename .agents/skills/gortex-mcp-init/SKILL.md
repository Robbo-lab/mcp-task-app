---
name: gortex-mcp-init
description: "Work in the mcp · __init__ area — 14 symbols across 1 files (84% cohesion)"
---

# mcp · __init__

14 symbols | 1 files | 84% cohesion

## When to Use

Use this skill when working on files in:
- `tests/mcp/conftest.py`

## Key Files

| File | Symbols |
|------|---------|
| `tests/mcp/conftest.py` | protocol_version, client, http_client, url, protocol_version, ... |

## Connected Communities

- **. +1 dirs · base_url** (1 cross-edges)

## How to Explore

```
analyze(operation:"communities", id:"community-67")
explore(operation:"context", task:"understand mcp · __init__", format:"gcx")
```

_`format: "gcx"` returns the [GCX1 compact wire format](../../docs/wire-format.md) — round-trippable, ~27% fewer tokens than JSON. Drop it for JSON output; agents using `@gortex/wire` or the Go `github.com/gortexhq/gcx-go` package decode either._
