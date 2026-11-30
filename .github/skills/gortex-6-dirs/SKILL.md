---
name: gortex-6-dirs
description: "Work in the . +6 dirs area — 67 symbols across 11 files (83% cohesion)"
---

# . +6 dirs

67 symbols | 11 files | 83% cohesion

## When to Use

Use this skill when working on files in:
- ``
- `app/llm/client.py`
- `app/llm/providers/gemini/client.py`
- `app/llm/providers/gemini/models.py`
- `app/llm/providers/openai/models.py`
- `example_llm_client/simulated_llm_client.py`
- `example_llm_client/simulated_llm_client_task_manager.py`
- `external-call::dep:httpx_sse.aconnect_sse`
- `tests/llm/gemini/test_client.py`
- `tests/llm/gemini/test_models.py`
- `tests/llm/openai/test_models.py`

## Key Files

| File | Symbols |
|------|---------|
| `` | extend, append |
| `app/llm/client.py` | kwargs, contents, provider, model, generate_content |
| `app/llm/providers/gemini/client.py` | model_override, _map_messages_to_contents, generate, stream, model_override, ... |
| `app/llm/providers/gemini/models.py` | Content, Role, GenerateContentRequest, TextPart, is_text_part, ... |
| `app/llm/providers/openai/models.py` | ChatCompletionAssistantMessage, ChatCompletionSystemMessage, ChatCompletionDeveloperMessage, ChatCompletionToolMessage |
| `example_llm_client/simulated_llm_client.py` | client, main_async, query, client, perform_initial_turn, ... |
| `example_llm_client/simulated_llm_client_task_manager.py` | run_mcp_demo, task_manager_main_async, client, get_available_tools, client, ... |
| `external-call::dep:httpx_sse.aconnect_sse` | httpx_sse.aconnect_sse |
| `tests/llm/gemini/test_client.py` | method_name, test_stream_generate_content_success, test_build_url_property, test_generate_content_success |
| `tests/llm/gemini/test_models.py` | test_text_part_parsing, test_text_part_property, test_request_model_dump, test_response_parsing, t |
| `tests/llm/openai/test_models.py` | test_system_message_simple, test_tool_message, test_assistant_message_with_refusal, test_developer_message_simple |

## Entry Points

- `app/llm/providers/gemini/client.py::GeminiClient.stream`
- `tests/llm/gemini/test_client.py::test_generate_content_success`
- `tests/llm/gemini/test_client.py::test_stream_generate_content_success`
- `example_llm_client/simulated_llm_client_task_manager.py::run_mcp_demo`
- `example_llm_client/simulated_llm_client.py::run_mcp_demo`

## Connected Communities

- **. +7 dirs** (7 cross-edges)
- **. +4 dirs · stream** (6 cross-edges)
- **. +3 dirs · get** (4 cross-edges)
- **llm/router +2 dirs** (3 cross-edges)
- **. +3 dirs · enqueue** (2 cross-edges)
- **providers/gemini +1 dirs** (2 cross-edges)
- **mcp +1 dirs** (1 cross-edges)
- **. +4 dirs · dispatch** (1 cross-edges)
- **. +3 dirs · dumps** (1 cross-edges)
- **. +1 dirs · AsyncMock** (1 cross-edges)

## How to Explore

```
analyze(operation:"communities", id:"community-62")
explore(operation:"context", task:"understand . +6 dirs", format:"gcx")
relations(operation:"usages", target:{symbol:"app/llm/providers/gemini/client.py::GeminiClient.stream"}, format:"gcx")
```

_`format: "gcx"` returns the [GCX1 compact wire format](../../docs/wire-format.md) — round-trippable, ~27% fewer tokens than JSON. Drop it for JSON output; agents using `@gortex/wire` or the Go `github.com/gortexhq/gcx-go` package decode either._
