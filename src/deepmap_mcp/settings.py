"""Application settings."""

from pathlib import Path
from typing import Any

from pydantic_settings import BaseSettings, SettingsConfigDict

from deepmap_mcp.types import TransportType


class Settings(BaseSettings):
    """Settings loaded from environment variables and CLI overrides."""

    model_config = SettingsConfigDict(env_prefix="DEEPMAP_MCP_", frozen=False, validate_assignment=True)

    server_name: str = "Model Context Protocol server for DepMap"
    transport: TransportType = TransportType.HTTP
    http_host: str = "localhost"
    http_port: int = 8001
    files_api_url: str = "https://depmap.org/portal/api/download/files"
    dataset_path: Path = Path.home() / ".cache" / "deepmap-mcp" / "CRISPRGeneEffect.csv"
    dataset_release_label: str = "DepMap 25Q3"

    def update(self, **kwargs: Any) -> None:
        """Apply runtime CLI overrides."""
        for key, value in kwargs.items():
            if key in Settings.model_fields and value is not None:
                setattr(self, key, value)


settings = Settings()
