from deepmap_mcp.tools import (
    get_depmap_dataset_metadata,
    get_depmap_gene_dependency_summary,
    get_depmap_top_cell_line_dependencies,
    search_depmap_gene,
)


async def test_search_tool() -> None:
    result = await search_depmap_gene(query_string="BRAF", limit=10)

    assert result.total_matches == 1
    assert result.matches[0].symbol == "BRAF"


async def test_summary_tool() -> None:
    result = await get_depmap_gene_dependency_summary(gene_symbol="KRAS")

    assert result.gene_symbol == "KRAS"
    assert result.cell_line_count == 5


async def test_top_dependencies_tool() -> None:
    result = await get_depmap_top_cell_line_dependencies(gene_symbol="KRAS", limit=2)

    assert len(result.top_dependencies) == 2
    assert result.top_dependencies[0].cell_line_id == "ACH-000003"


async def test_metadata_tool() -> None:
    result = await get_depmap_dataset_metadata()

    assert result.gene_count == 3
