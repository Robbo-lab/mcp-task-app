from app.core.settings import settings
from tests.mcp.conftest import base_url_env_or_default, protocol_version_env_or_default


def test_mcp_base_url_default(monkeypatch):
    monkeypatch.delenv("MCP_BASE_URL", raising=False)
    assert base_url_env_or_default() == settings.mcp_base_url.rstrip("/")


def test_mcp_base_url_env_override(monkeypatch):
    monkeypatch.setenv("MCP_BASE_URL", "http://example.com:9000/")
    assert base_url_env_or_default() == "http://example.com:9000"


def test_mcp_protocol_version_default(monkeypatch):
    monkeypatch.delenv("MCP_PROTOCOL_VERSION", raising=False)
    assert protocol_version_env_or_default() == "2026-07-28"


def test_mcp_protocol_version_env_override(monkeypatch):
    monkeypatch.setenv("MCP_PROTOCOL_VERSION", "1900-01-01")
    assert protocol_version_env_or_default() == "1900-01-01"
