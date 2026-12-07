---
name: gortex-api-3-dirs
description: "Work in the api +3 dirs area — 19 symbols across 4 files (84% cohesion)"
---

# api +3 dirs

19 symbols | 4 files | 84% cohesion

## When to Use

Use this skill when working on files in:
- `app/api/task_handler.py`
- `app/data/database_objects.py`
- `app/services/database.py`
- `tests/misc/test_database.py`

## Key Files

| File | Symbols |
|------|---------|
| `app/api/task_handler.py` | __from_db_to_pl, name, delete_task, db, name_or_id, ... |
| `app/data/database_objects.py` | DBTestObject |
| `app/services/database.py` | DataBaseMethods |
| `tests/misc/test_database.py` | MyTestCase, test_get_object_by_name, test_object_delete, test_add_to_db, test_db_query, ... |

## Entry Points

- `tests/misc/test_database.py::MyTestCase.test_db_query`
- `tests/misc/test_database.py::MyTestCase.test_object_delete`
- `app/api/task_handler.py::TaskHandler.delete_task`

## Connected Communities

- **utils +6 dirs** (5 cross-edges)
- **misc +3 dirs** (1 cross-edges)
- **. +6 dirs** (1 cross-edges)

## How to Explore

```
analyze(operation:"communities", id:"community-3")
explore(operation:"context", task:"understand api +3 dirs", format:"gcx")
relations(operation:"usages", target:{symbol:"tests/misc/test_database.py::MyTestCase.test_db_query"}, format:"gcx")
```

_`format: "gcx"` returns the [GCX1 compact wire format](../../docs/wire-format.md) — round-trippable, ~27% fewer tokens than JSON. Drop it for JSON output; agents using `@gortex/wire` or the Go `github.com/gortexhq/gcx-go` package decode either._
