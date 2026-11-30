---
name: gortex-1-dirs-explain-conversion-prompt
description: "Work in the . +1 dirs · explain_conversion_prompt area — 11 symbols across 4 files (100% cohesion)"
---

# . +1 dirs · explain_conversion_prompt

11 symbols | 4 files | 100% cohesion

## When to Use

Use this skill when working on files in:
- `app/mcp/mcp_prompts/converter_prompts.py`
- `app/mcp/mcp_prompts/task_manager_promts.py`
- `external-call::dep:fastmcp.prompts.Message`
- `main.py`

## Key Files

| File | Symbols |
|------|---------|
| `app/mcp/mcp_prompts/converter_prompts.py` | input_value, explain_conversion_prompt, input_unit, target_unit |
| `app/mcp/mcp_prompts/task_manager_promts.py` | task_manager_prompt, user_request |
| `external-call::dep:fastmcp.prompts.Message` | fastmcp.prompts.Message |
| `main.py` | input_unit, _prompt_explain_conversion, input_value, target_unit |

## How to Explore

```
analyze(operation:"communities", id:"community-8")
explore(operation:"context", task:"understand . +1 dirs · explain_conversion_prompt", format:"gcx")
```

_`format: "gcx"` returns the [GCX1 compact wire format](../../docs/wire-format.md) — round-trippable, ~27% fewer tokens than JSON. Drop it for JSON output; agents using `@gortex/wire` or the Go `github.com/gortexhq/gcx-go` package decode either._
