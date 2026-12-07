---
name: gortex-3-dirs-enqueue
description: "Work in the . +3 dirs · enqueue area — 58 symbols across 10 files (86% cohesion)"
---

# . +3 dirs · enqueue

58 symbols | 10 files | 86% cohesion

## When to Use

Use this skill when working on files in:
- ``
- `app/llm/client.py`
- `app/llm/core/queue.py`
- `app/llm/core/router.py`
- `external-call::dep:app.llm.state.queue`
- `external-call::stdlib:anyio`
- `main.py`
- `tests/unit/llm/router/test_client.py`
- `tests/unit/llm/router/test_queue.py`
- `tests/unit/llm/router/test_router.py`

## Key Files

| File | Symbols |
|------|---------|
| `` | add, now |
| `app/llm/client.py` | contents, enqueue_content, ModelNamespace, provider, kwargs, ... |
| `app/llm/core/queue.py` | Ok, JobStatus, max_workers, job_id, get_job, ... |
| `app/llm/core/router.py` | LLMRouteRequest, ChatMessage |
| `external-call::dep:app.llm.state.queue` | app.llm.state.queue |
| `external-call::stdlib:anyio` | anyio |
| `main.py` | app, lifespan |
| `tests/unit/llm/router/test_client.py` | mock_router, test_llm_client_generate_content_messages |
| `tests/unit/llm/router/test_queue.py` | test_queue_wait_for_result_failure, test_queue_enqueue_and_get, test_queue_worker_failure, contents, should_fail, ... |
| `tests/unit/llm/router/test_router.py` | messages, extra, model, test_route_request_conversion, test_router_generate_no_client |

## Entry Points

- `tests/unit/llm/router/test_queue.py::test_queue_worker_failure`
- `tests/unit/llm/router/test_queue.py::test_queue_worker_success`
- `app/llm/core/queue.py::AnyIOModelQueue._worker`
- `tests/unit/llm/router/test_queue.py::test_queue_wait_for_result_failure`
- `tests/unit/llm/router/test_queue.py::test_queue_wait_for_result_success`

## Connected Communities

- **. +2 dirs · generate** (3 cross-edges)
- **. +3 dirs · get** (3 cross-edges)
- **. +3 dirs · miles_to_kilometers_value** (2 cross-edges)
- **llm +1 dirs** (1 cross-edges)
- **. +7 dirs** (1 cross-edges)

## How to Explore

```
analyze(operation:"communities", id:"community-80")
explore(operation:"context", task:"understand . +3 dirs · enqueue", format:"gcx")
relations(operation:"usages", target:{symbol:"tests/unit/llm/router/test_queue.py::test_queue_worker_failure"}, format:"gcx")
```

_`format: "gcx"` returns the [GCX1 compact wire format](../../docs/wire-format.md) — round-trippable, ~27% fewer tokens than JSON. Drop it for JSON output; agents using `@gortex/wire` or the Go `github.com/gortexhq/gcx-go` package decode either._
