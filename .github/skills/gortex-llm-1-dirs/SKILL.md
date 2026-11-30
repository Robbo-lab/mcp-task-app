---
name: gortex-llm-1-dirs
description: "Work in the llm +1 dirs area — 11 symbols across 2 files (65% cohesion)"
---

# llm +1 dirs

11 symbols | 2 files | 65% cohesion

## When to Use

Use this skill when working on files in:
- `app/llm/client.py`
- `tests/unit/llm/router/test_client.py`

## Key Files

| File | Symbols |
|------|---------|
| `app/llm/client.py` | __init__, router, LLMClient, queue |
| `tests/unit/llm/router/test_client.py` | test_llm_client_enqueue_content, test_llm_client_enqueue_no_queue, mock_router, test_llm_client_generate_content_string, mock_router, ... |

## Connected Communities

- **. +3 dirs · miles_to_kilometers_value** (1 cross-edges)

## How to Explore

```
analyze(operation:"communities", id:"community-79")
explore(operation:"context", task:"understand llm +1 dirs", format:"gcx")
```

_`format: "gcx"` returns the [GCX1 compact wire format](../../docs/wire-format.md) — round-trippable, ~27% fewer tokens than JSON. Drop it for JSON output; agents using `@gortex/wire` or the Go `github.com/gortexhq/gcx-go` package decode either._
