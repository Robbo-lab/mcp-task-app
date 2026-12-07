---
name: gortex-2-dirs-register-resources
description: "Work in the . +2 dirs · register_resources area — 24 symbols across 6 files (93% cohesion)"
---

# . +2 dirs · register_resources

24 symbols | 6 files | 93% cohesion

## When to Use

Use this skill when working on files in:
- `app/utils/resource_definition.py`
- `app/utils/resource_utils.py`
- `external-call::dep:fastmcp.resources.BinaryResource`
- `external-call::dep:fastmcp.resources.TextResource`
- `external-call::dep:pydantic.AnyUrl`
- `tests/mcp/test_resources.py`

## Key Files

| File | Symbols |
|------|---------|
| `app/utils/resource_definition.py` | ResourceDefinition |
| `app/utils/resource_utils.py` | register_resources, definitions, include_static, mcp, uri_template |
| `external-call::dep:fastmcp.resources.BinaryResource` | fastmcp.resources.BinaryResource |
| `external-call::dep:fastmcp.resources.TextResource` | fastmcp.resources.TextResource |
| `external-call::dep:pydantic.AnyUrl` | pydantic.AnyUrl |
| `tests/mcp/test_resources.py` | resource, resource, kwargs, mock_payload_func, __init__, ... |

## Connected Communities

- **. +4 dirs · stream** (1 cross-edges)
- **. +6 dirs** (1 cross-edges)
- **utils** (1 cross-edges)

## How to Explore

```
analyze(operation:"communities", id:"community-71")
explore(operation:"context", task:"understand . +2 dirs · register_resources", format:"gcx")
```

_`format: "gcx"` returns the [GCX1 compact wire format](../../docs/wire-format.md) — round-trippable, ~27% fewer tokens than JSON. Drop it for JSON output; agents using `@gortex/wire` or the Go `github.com/gortexhq/gcx-go` package decode either._
