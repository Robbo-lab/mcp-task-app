# Optional command runner: https://github.com/casey/just
# Install: `uv tool install rust-just` (or see README "Tool Installation Notes").
# Every recipe uses uv, so it behaves the same on macOS, Linux and Windows.
# Run `just` on its own to list the recipes.
#
# `check` and `test` run the same commands as CI (.github/workflows/ci.yml),
# so if `just ci` passes locally, the lint and unit-test jobs will pass too.

set windows-shell := ["powershell.exe", "-NoLogo", "-NoProfile", "-Command"]

# list the available recipes
default:
    @just --list

# install the app and dev dependencies into .venv
install-deps:
    uv sync

# start the HTTP + MCP server on http://localhost:8003
run:
    uv run python main.py

# auto-fix lint and formatting problems (changes files)
fix:
    uv run ruff check --fix .
    uv run ruff format .

# lint, format and type check exactly as CI does (changes nothing)
check:
    uv run ruff check --no-fix .
    uv run ruff format --check .
    uv run ty check .

# unit tests exactly as CI does (no server needed)
test:
    uv run pytest tests/unit tests/misc -ra

# integration tests as CI does: start the server first with `just run` in another terminal
test-integration:
    uv run pytest tests/mcp tests/llm -ra

# everything CI runs that doesn't need a live server: run this before you push
ci: check test

# re-export requirements*.txt from uv.lock, so pip, uv and CI install identical versions
export-requirements:
    uv export --frozen --no-dev --no-hashes --no-emit-project -o requirements.txt
    uv export --frozen --no-hashes --no-emit-project -o requirements-dev.txt

# upgrade every dependency in uv.lock, then re-export requirements*.txt (maintainers)
update-dependencies:
    uv lock --upgrade
    just export-requirements
