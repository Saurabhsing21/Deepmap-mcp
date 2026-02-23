"""Server setup and tool registration."""

from importlib import resources

from mcp.server.fastmcp import FastMCP

from deepmap_mcp.settings import settings
from deepmap_mcp.tools import (
    get_depmap_dataset_metadata,
    get_depmap_gene_dependency_summary,
    get_depmap_top_cell_line_dependencies,
    search_depmap_gene,
)


def _read_text(path: str) -> str:
    package = "deepmap_mcp"
    return resources.files(package).joinpath(path).read_text(encoding="utf-8")


def create_server() -> FastMCP:
    """Create and configure FastMCP instance."""
    mcp = FastMCP(
        name=settings.server_name,
        host=settings.http_host,
        port=settings.http_port,
    )

    mcp.tool(
        name="search_depmap_gene",
        description=_read_text("tools/search_gene/description.txt"),
        annotations={
            "readOnlyHint": True,
            "destructiveHint": False,
            "idempotentHint": True,
            "openWorldHint": True,
        },
    )(search_depmap_gene)

    mcp.tool(
        name="get_depmap_gene_dependency_summary",
        description=_read_text("tools/summary/description.txt"),
        annotations={
            "readOnlyHint": True,
            "destructiveHint": False,
            "idempotentHint": True,
            "openWorldHint": True,
        },
    )(get_depmap_gene_dependency_summary)

    mcp.tool(
        name="get_depmap_top_cell_line_dependencies",
        description=_read_text("tools/top_dependencies/description.txt"),
        annotations={
            "readOnlyHint": True,
            "destructiveHint": False,
            "idempotentHint": True,
            "openWorldHint": True,
        },
    )(get_depmap_top_cell_line_dependencies)

    mcp.tool(
        name="get_depmap_dataset_metadata",
        description=_read_text("tools/metadata/description.txt"),
        annotations={
            "readOnlyHint": True,
            "destructiveHint": False,
            "idempotentHint": True,
            "openWorldHint": True,
        },
    )(get_depmap_dataset_metadata)

    return mcp
