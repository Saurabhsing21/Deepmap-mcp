import pytest

from deepmap_mcp.client import get_client


def test_search_gene_partial_match() -> None:
    result = get_client().search_gene("GFR", limit=5)

    assert result.total_matches >= 1
    assert result.matches[0].symbol == "EGFR"


def test_summary_for_egfr() -> None:
    result = get_client().get_gene_dependency_summary("EGFR")

    assert result.gene_symbol == "EGFR"
    assert result.cell_line_count == 5
    assert result.strong_dependency_count == 3
    assert result.average_gene_effect == pytest.approx(-0.8)


def test_top_dependencies_ranked() -> None:
    result = get_client().get_top_cell_line_dependencies("EGFR", limit=3)

    assert len(result.top_dependencies) == 3
    assert result.top_dependencies[0].cell_line_id == "ACH-000004"
    assert result.top_dependencies[0].gene_effect == pytest.approx(-2.0)


def test_metadata_has_table_shape() -> None:
    metadata = get_client().get_dataset_metadata()

    assert metadata.row_count == 5
    assert metadata.gene_count == 3


def test_unknown_gene_raises() -> None:
    with pytest.raises(ValueError, match="not found"):
        get_client().get_gene_dependency_summary("NOT_A_GENE")
