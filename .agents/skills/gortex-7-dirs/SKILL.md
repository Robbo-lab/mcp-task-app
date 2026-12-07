---
name: gortex-7-dirs
description: "Work in the . +7 dirs area — 16 symbols across 10 files (63% cohesion)"
---

# . +7 dirs

16 symbols | 10 files | 63% cohesion

## When to Use

Use this skill when working on files in:
- ``
- `app/llm/base.py`
- `app/llm/core/router.py`
- `example_llm_client/simulated_llm_client.py`
- `example_llm_client/simulated_llm_client_task_manager.py`
- `external-call::stdlib:httpx`
- `tests/llm/agnostic/test_base.py`
- `tests/llm/gemini/test_client.py`
- `tests/llm/openai/test_client.py`
- `tests/mcp/conftest.py`

## Key Files

| File | Symbols |
|------|---------|
| `` | Mock, unittest.mock.Mock |
| `app/llm/base.py` | request, LLMRequest, generate |
| `app/llm/core/router.py` | to_llm_request |
| `example_llm_client/simulated_llm_client.py` | client, run_simple_demo |
| `example_llm_client/simulated_llm_client_task_manager.py` | run_simple_demo, client |
| `external-call::stdlib:httpx` | httpx |
| `tests/llm/agnostic/test_base.py` | test_llm_request_dataclass |
| `tests/llm/gemini/test_client.py` | test_generate_success |
| `tests/llm/openai/test_client.py` | test_openai_generate_success, test_openai_generate_error_handling |
| `tests/mcp/conftest.py` | http_client |

## Entry Points

- `tests/llm/openai/test_client.py::test_openai_generate_error_handling`
- `tests/llm/gemini/test_client.py::test_generate_success`
- `tests/llm/openai/test_client.py::test_openai_generate_success`

## Connected Communities

- **. +4 dirs · stream** (4 cross-edges)
- **. +3 dirs · get** (3 cross-edges)
- **. +6 dirs** (2 cross-edges)
- **. +3 dirs · miles_to_kilometers_value** (1 cross-edges)

## How to Explore

```
analyze(operation:"communities", id:"community-63")
explore(operation:"context", task:"understand . +7 dirs", format:"gcx")
relations(operation:"usages", target:{symbol:"tests/llm/openai/test_client.py::test_openai_generate_error_handling"}, format:"gcx")
```

_`format: "gcx"` returns the [GCX1 compact wire format](../../docs/wire-format.md) — round-trippable, ~27% fewer tokens than JSON. Drop it for JSON output; agents using `@gortex/wire` or the Go `github.com/gortexhq/gcx-go` package decode either._
