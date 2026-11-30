---
name: gortex-llm-router-2-dirs
description: "Work in the llm/router +2 dirs area — 14 symbols across 4 files (62% cohesion)"
---

# llm/router +2 dirs

14 symbols | 4 files | 62% cohesion

## When to Use

Use this skill when working on files in:
- `app/llm/base.py`
- `tests/llm/agnostic/test_base.py`
- `tests/unit/llm/router/test_queue.py`
- `tests/unit/llm/router/test_router.py`

## Key Files

| File | Symbols |
|------|---------|
| `app/llm/base.py` | LLMResponse |
| `tests/llm/agnostic/test_base.py` | request, generate, generate, test_llm_response_dataclass, request, ... |
| `tests/unit/llm/router/test_queue.py` | request, generate |
| `tests/unit/llm/router/test_router.py` | generate, request |

## How to Explore

```
analyze(operation:"communities", id:"community-0")
explore(operation:"context", task:"understand llm/router +2 dirs", format:"gcx")
```

_`format: "gcx"` returns the [GCX1 compact wire format](../../docs/wire-format.md) — round-trippable, ~27% fewer tokens than JSON. Drop it for JSON output; agents using `@gortex/wire` or the Go `github.com/gortexhq/gcx-go` package decode either._
