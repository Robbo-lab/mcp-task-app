import importlib
import inspect
from pathlib import Path

from fastapi import APIRouter, HTTPException


class Router:
    # Routers must have the word "_router" in it

    system_router = APIRouter(prefix="", tags=["system"])
    task_router = APIRouter(prefix="", tags=["task"])

    @classmethod
    def load_all_routes(cls):
        """Import every route_*.py module so its endpoints attach to the routers.

        Modules are imported by their package name (e.g. app.routes.route_llm),
        so Python runs each one only once: calling this twice, or importing a
        route module elsewhere first, cannot register its endpoints again.
        The folder is found from this file, so the current folder doesn't matter.
        """
        routes_dir = Path(__file__).resolve().parent
        project_root = routes_dir.parents[1]
        for path in sorted(routes_dir.rglob("route_*.py")):
            module_name = ".".join(path.relative_to(project_root).with_suffix("").parts)
            importlib.import_module(module_name)

    @classmethod
    def add_routes_to_app(cls, app):
        print("Adding routes to app")
        for name, prop in inspect.getmembers(cls):
            if inspect.ismethod(prop) or inspect.isfunction(prop):
                continue

            if "_router" in name:
                print(name)
                app.include_router(prop)

    @classmethod
    def get_router(cls, router_name):
        if "router" in router_name:
            try:
                return getattr(cls, router_name)
            except ModuleNotFoundError as err:
                raise HTTPException(status_code=404, detail="Router not found") from err
        else:
            try:
                return getattr(cls, router_name + "_router")
            except ModuleNotFoundError as err:
                raise HTTPException(status_code=404, detail="Router not found") from err
