---
name: gortex-3-dirs-dumps
description: "Work in the . +3 dirs · dumps area — 10 symbols across 4 files (79% cohesion)"
---

# . +3 dirs · dumps

10 symbols | 4 files | 79% cohesion

## When to Use

Use this skill when working on files in:
- ``
- `example_llm_client/simulated_llm_client.py`
- `tests/llm/gemini/test_client.py`
- `tests/llm/openai/test_client.py`

## Key Files

| File | Symbols |
|------|---------|
| `` | dumps, json |
| `example_llm_client/simulated_llm_client.py` | call, handle_manual_tool_call |
| `tests/llm/gemini/test_client.py` | MockSSEEvent, data, __init__ |
| `tests/llm/openai/test_client.py` | __init__, is_json, data |

## How to Explore

```
analyze(operation:"communities", id:"community-60")
explore(operation:"context", task:"understand . +3 dirs · dumps", format:"gcx")
```

_`format: "gcx"` returns the [GCX1 compact wire format](../../docs/wire-format.md) — round-trippable, ~27% fewer tokens than JSON. Drop it for JSON output; agents using `@gortex/wire` or the Go `github.com/gortexhq/gcx-go` package decode either._
