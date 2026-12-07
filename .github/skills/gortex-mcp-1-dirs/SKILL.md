---
name: gortex-mcp-1-dirs
description: "Work in the mcp +1 dirs area — 33 symbols across 5 files (87% cohesion)"
---

# mcp +1 dirs

33 symbols | 5 files | 87% cohesion

## When to Use

Use this skill when working on files in:
- ``
- `tests/mcp/conftest.py`
- `tests/mcp/test_lifecycle.py`
- `tests/mcp/test_prompts.py`
- `tests/mcp/test_tools.py`

## Key Files

| File | Symbols |
|------|---------|
| `` | setdefault, loads, pop, join |
| `tests/mcp/conftest.py` | rpc_id, rpc, request_meta, parse_mcp_response, kwargs, ... |
| `tests/mcp/test_lifecycle.py` | protocol_version, protocol_version, mcp_client, test_request_without_meta_rejected, mcp_url, ... |
| `tests/mcp/test_prompts.py` | test_prompts_list, mcp_client |
| `tests/mcp/test_tools.py` | test_tools_call_miles_to_km, mcp_client, mcp_client, test_tools_list |

## Entry Points

- `tests/mcp/test_tools.py::test_tools_list`
- `tests/mcp/test_tools.py::test_tools_call_miles_to_km`

## Connected Communities

- **mcp · test_streaming_response** (1 cross-edges)
- **. +3 dirs · get** (1 cross-edges)
- **. +2 dirs · get_current_principal** (1 cross-edges)
- **. +1 dirs · main** (1 cross-edges)

## How to Explore

```
analyze(operation:"communities", id:"community-65")
explore(operation:"context", task:"understand mcp +1 dirs", format:"gcx")
relations(operation:"usages", target:{symbol:"tests/mcp/test_tools.py::test_tools_list"}, format:"gcx")
```

_`format: "gcx"` returns the [GCX1 compact wire format](../../docs/wire-format.md) — round-trippable, ~27% fewer tokens than JSON. Drop it for JSON output; agents using `@gortex/wire` or the Go `github.com/gortexhq/gcx-go` package decode either._
