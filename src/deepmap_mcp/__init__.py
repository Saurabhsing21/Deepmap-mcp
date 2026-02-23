"""DeepMap MCP package."""

from importlib import metadata

PACKAGE_NAME = "deepmap-mcp"

try:
    __version__ = metadata.version(PACKAGE_NAME)
except metadata.PackageNotFoundError:  # pragma: no cover
    __version__ = "0.0.0"
