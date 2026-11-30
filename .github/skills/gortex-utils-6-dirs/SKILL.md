---
name: gortex-utils-6-dirs
description: "Work in the utils +6 dirs area — 71 symbols across 8 files (92% cohesion)"
---

# utils +6 dirs

71 symbols | 8 files | 92% cohesion

## When to Use

Use this skill when working on files in:
- `app/api/task_handler.py`
- `app/mcp/mcp_tools/task_manager.py`
- `app/routes/route_tasks.py`
- `app/services/database.py`
- `app/utils/get_principal.py`
- `app/utils/permissions.py`
- `external-call::dep:fastapi.Depends`
- `tests/misc/test_tasks.py`

## Key Files

| File | Symbols |
|------|---------|
| `app/api/task_handler.py` | TaskHandler |
| `app/mcp/mcp_tools/task_manager.py` | principal, create_task_tool, CompleteTaskInput, session, body, ... |
| `app/routes/route_tasks.py` | session, complete_task, session, name, create_task, ... |
| `app/services/database.py` | session, clear_table, get_session_api, db_object |
| `app/utils/get_principal.py` | Principal |
| `app/utils/permissions.py` | enforce_task_write_permissions, p, p, enforce_task_read_permissions |
| `external-call::dep:fastapi.Depends` | fastapi.Depends |
| `tests/misc/test_tasks.py` | test_deleting_tasks, test_creating_tasks, test_list_tasks_and_filtering, TaskTests, test_adding_task_to_db, ... |

## Entry Points

- `tests/misc/test_tasks.py::TaskTests.test_deleting_tasks`
- `app/mcp/mcp_tools/task_manager.py::complete_task_tool`
- `tests/misc/test_tasks.py::TaskTests.test_finding_task_by_id`
- `tests/misc/test_tasks.py::TaskTests.test_finding_task_by_name`
- `tests/misc/test_tasks.py::TaskTests.test_list_tasks_and_filtering`

## Connected Communities

- **. +5 dirs** (9 cross-edges)

## How to Explore

```
analyze(operation:"communities", id:"community-77")
explore(operation:"context", task:"understand utils +6 dirs", format:"gcx")
relations(operation:"usages", target:{symbol:"tests/misc/test_tasks.py::TaskTests.test_deleting_tasks"}, format:"gcx")
```

_`format: "gcx"` returns the [GCX1 compact wire format](../../docs/wire-format.md) — round-trippable, ~27% fewer tokens than JSON. Drop it for JSON output; agents using `@gortex/wire` or the Go `github.com/gortexhq/gcx-go` package decode either._
