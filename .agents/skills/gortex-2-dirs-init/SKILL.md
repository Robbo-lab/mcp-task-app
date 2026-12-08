---
name: gortex-2-dirs-init
description: "Work in the . +2 dirs · __init__ area — 10 symbols across 3 files (91% cohesion)"
---

# . +2 dirs · __init__

10 symbols | 3 files | 91% cohesion

## When to Use

Use this skill when working on files in:
- ``
- `app/llm/providers/gemini/client.py`
- `app/llm/providers/openai/client.py`

## Key Files

| File | Symbols |
|------|---------|
| `` | rstrip |
| `app/llm/providers/gemini/client.py` | __init__, base_url, api_key, model_name |
| `app/llm/providers/openai/client.py` | base_url, api_key, extra_headers, model_name, __init__ |

## How to Explore

```
analyze(operation:"communities", id:"community-5")
explore(operation:"context", task:"understand . +2 dirs · __init__", format:"gcx")
```

_`format: "gcx"` returns the [GCX1 compact wire format](../../docs/wire-format.md) — round-trippable, ~27% fewer tokens than JSON. Drop it for JSON output; agents using `@gortex/wire` or the Go `github.com/gortexhq/gcx-go` package decode either._
