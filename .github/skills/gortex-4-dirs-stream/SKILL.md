---
name: gortex-4-dirs-stream
description: "Work in the . +4 dirs · stream area — 24 symbols across 8 files (72% cohesion)"
---

# . +4 dirs · stream

24 symbols | 8 files | 72% cohesion

## When to Use

Use this skill when working on files in:
- ``
- `app/llm/base.py`
- `app/llm/providers/openai/client.py`
- `app/llm/providers/openai/models.py`
- `external-call::dep:pydantic.TypeAdapter`
- `tests/llm/agnostic/test_base.py`
- `tests/llm/openai/test_client.py`
- `tests/llm/openai/test_models.py`

## Key Files

| File | Symbols |
|------|---------|
| `` | replace, update |
| `app/llm/base.py` | LLMProviderError |
| `app/llm/providers/openai/client.py` | stream, _get_headers, OpenAIClient, provider_name, request, ... |
| `app/llm/providers/openai/models.py` | ResponseFormatJsonSchema, ChatCompletionStreamResponse, ChatCompletionRequest, ChatCompletionUserMessage, ChatCompletionResponse |
| `external-call::dep:pydantic.TypeAdapter` | pydantic.TypeAdapter |
| `tests/llm/agnostic/test_base.py` | test_llm_provider_error |
| `tests/llm/openai/test_client.py` | test_openrouter_extra_headers, test_openrouter_provider_name, test_openai_stream_success |
| `tests/llm/openai/test_models.py` | test_response_parsing, test_user_message_simple, test_request_structured_outputs, test_invalid_role |

## Entry Points

- `tests/llm/openai/test_client.py::test_openai_stream_success`
- `app/llm/providers/openai/client.py::OpenAIClient.stream`

## Connected Communities

- **. +7 dirs** (3 cross-edges)
- **. +6 dirs** (2 cross-edges)
- **. +3 dirs · miles_to_kilometers_value** (2 cross-edges)
- **llm/router +2 dirs** (2 cross-edges)
- **mcp +1 dirs** (1 cross-edges)
- **. +1 dirs · AsyncMock** (1 cross-edges)
- **. +3 dirs · get** (1 cross-edges)

## How to Explore

```
analyze(operation:"communities", id:"community-1")
explore(operation:"context", task:"understand . +4 dirs · stream", format:"gcx")
relations(operation:"usages", target:{symbol:"tests/llm/openai/test_client.py::test_openai_stream_success"}, format:"gcx")
```

_`format: "gcx"` returns the [GCX1 compact wire format](../../docs/wire-format.md) — round-trippable, ~27% fewer tokens than JSON. Drop it for JSON output; agents using `@gortex/wire` or the Go `github.com/gortexhq/gcx-go` package decode either._
