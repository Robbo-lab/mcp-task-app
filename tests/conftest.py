"""Shared pytest setup for every test folder."""

import atexit
import os
import shutil
import tempfile
from pathlib import Path

# Point the app at a throwaway SQLite file before any test imports it.
# app/services/database.py reads DATABASE_URL at import time, so this has to run
# first: without it the tests write to the developer's real Database.db.
# Always overridden (not setdefault) so tests can never touch a real database.
_TEST_DB_DIR = Path(tempfile.mkdtemp(prefix="mcp-task-app-tests-"))
os.environ["DATABASE_URL"] = f"sqlite:///{(_TEST_DB_DIR / 'test.db').as_posix()}"
atexit.register(shutil.rmtree, _TEST_DB_DIR, ignore_errors=True)
