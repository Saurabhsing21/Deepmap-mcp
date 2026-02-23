"""Tool for aggregate gene dependency statistics."""

from typing import Annotated

from pydantic import Field

from deepmap_mcp.client import get_client
from deepmap_mcp.model import GeneDependencySummary


async def get_depmap_gene_dependency_summary(
    gene_symbol: Annotated[
        str,
        Field(description="HGNC gene symbol, for example 'EGFR'"),
    ],
) -> GeneDependencySummary:
    """Return aggregate dependency metrics for a gene across all cell lines."""
    return get_client().get_gene_dependency_summary(gene_symbol=gene_symbol)
