"""Regression tests for route loading and the database location."""

import os
from pathlib import Path

from fastapi.routing import APIRoute

import app.routes.route_llm  # noqa: F401  imported normally first, as other tests do
from app.routes.router_handler import Router
from app.services import database


def _system_route_keys() -> list[tuple[str, tuple[str, ...]]]:
    return [
        (route.path, tuple(sorted(route.methods or ())))
        for route in Router.system_router.routes
        if isinstance(route, APIRoute)
    ]


def test_load_all_routes_does_not_duplicate_routes():
    Router.load_all_routes()
    Router.load_all_routes()

    keys = _system_route_keys()
    assert ("/v1/llm/generate", ("POST",)) in keys
    assert len(keys) == len(set(keys)), "a route module was registered twice"


def test_default_database_path_is_project_root():
    project_root = Path(__file__).resolve().parents[2]
    assert project_root / "Database.db" == database.DEFAULT_DATABASE_PATH


def test_tests_use_a_temporary_database():
    assert "mcp-task-app-tests-" in os.environ["DATABASE_URL"]
    assert str(database.Engine.url) == os.environ["DATABASE_URL"]
