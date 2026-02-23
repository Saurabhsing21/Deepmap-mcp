"""Tool for searching gene symbols in DepMap."""

from typing import Annotated

from pydantic import Field

from deepmap_mcp.client import get_client
from deepmap_mcp.model import SearchResult


async def search_depmap_gene(
    query_string: Annotated[
        str,
        Field(description="Gene search input, for example 'EGFR' or 'BRAF'"),
    ],
    limit: Annotated[
        int,
        Field(description="Maximum number of matches to return", ge=1, le=100),
    ] = 10,
) -> SearchResult:
    """Search the dataset for gene symbols matching a query string."""
    return get_client().search_gene(query_string=query_string, limit=limit)
