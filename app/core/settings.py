"""Centralised storage for configuration settings used throughout the application."""

import os

from pydantic import BaseModel, ConfigDict, NonNegativeInt


class Settings(BaseModel):
    """
    Application configuration settings.

    It is expected that most code will access these defaults through the
    module-level instance (settings).
    """

    model_config = ConfigDict(validate_default=True)
    server_host: str = "localhost"
    server_port: NonNegativeInt = 8003
    mcp_base_url: str = "http://localhost:8003"
    mcp_protocol_version: str = "2026-07-28"


# Create the instance for import by other modules.
settings = Settings()


def get_mcp_base_url() -> str:
    """
    Effective base URL.
    Returns env var MCP_BASE_URL if set, else the settings default.
    """
    return os.getenv("MCP_BASE_URL", settings.mcp_base_url).rstrip("/")


def get_mcp_protocol_version() -> str:
    """
    Effective protocol version.
    Returns env var MCP_PROTOCOL_VERSION if set, else the settings default.
    """
    return os.getenv("MCP_PROTOCOL_VERSION", settings.mcp_protocol_version)
