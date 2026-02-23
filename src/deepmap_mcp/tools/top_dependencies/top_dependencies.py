"""Tool for top cell-line dependencies per gene."""

from typing import Annotated

from pydantic import Field

from deepmap_mcp.client import get_client
from deepmap_mcp.model import TopDependenciesResult


async def get_depmap_top_cell_line_dependencies(
    gene_symbol: Annotated[
        str,
        Field(description="HGNC gene symbol, for example 'KRAS'"),
    ],
    limit: Annotated[
        int,
        Field(description="How many strongest dependencies to return", ge=1, le=100),
    ] = 10,
) -> TopDependenciesResult:
    """Return the strongest cell-line dependencies for a gene."""
    return get_client().get_top_cell_line_dependencies(gene_symbol=gene_symbol, limit=limit)
