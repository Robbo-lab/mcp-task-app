---
name: gortex-5-dirs
description: "Work in the . +5 dirs area — 44 symbols across 9 files (77% cohesion)"
---

# . +5 dirs

44 symbols | 9 files | 77% cohesion

## When to Use

Use this skill when working on files in:
- ``
- `app/api/task_handler.py`
- `app/data/database_objects.py`
- `app/mcp/mcp_tools/miles_to_km.py`
- `app/routes/route_llm.py`
- `app/routes/router_handler.py`
- `app/services/database.py`
- `external-call::dep:app.llm.state.client`
- `external-call::dep:fastapi.HTTPException`

## Key Files

| File | Symbols |
|------|---------|
| `` | datetime.datetime, now |
| `app/api/task_handler.py` | db, complete_task, add_task_to_db, task, db, ... |
| `app/data/database_objects.py` | DBTask |
| `app/mcp/mcp_tools/miles_to_km.py` | miles_to_kilometers, body, MilestoKmResponse, MilestoKmRequest |
| `app/routes/route_llm.py` | generate_async, request, get_job_status, request, job_id, ... |
| `app/routes/router_handler.py` | get_router, router_name |
| `app/services/database.py` | add_object, db, object_id, db, name, ... |
| `external-call::dep:app.llm.state.client` | app.llm.state.client |
| `external-call::dep:fastapi.HTTPException` | fastapi.HTTPException |

## Entry Points

- `app/services/database.py::DataBaseMethods.query_db`
- `app/api/task_handler.py::TaskHandler.complete_task`
- `app/mcp/mcp_tools/miles_to_km.py::miles_to_kilometers`
- `app/services/database.py::DataBaseMethods.add_object`

## Connected Communities

- **api +3 dirs** (2 cross-edges)
- **. +3 dirs · miles_to_kilometers_value** (1 cross-edges)
- **. +3 dirs · health** (1 cross-edges)
- **. +3 dirs · enqueue** (1 cross-edges)

## How to Explore

```
analyze(operation:"communities", id:"community-7")
explore(operation:"context", task:"understand . +5 dirs", format:"gcx")
relations(operation:"usages", target:{symbol:"app/services/database.py::DataBaseMethods.query_db"}, format:"gcx")
```

_`format: "gcx"` returns the [GCX1 compact wire format](../../docs/wire-format.md) — round-trippable, ~27% fewer tokens than JSON. Drop it for JSON output; agents using `@gortex/wire` or the Go `github.com/gortexhq/gcx-go` package decode either._
