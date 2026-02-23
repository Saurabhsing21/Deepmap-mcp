"""Response models for MCP tools."""

from pydantic import BaseModel, Field


class SearchMatch(BaseModel):
    symbol: str = Field(description="Canonical gene symbol")
    column_name: str = Field(description="Column name in the DepMap CSV")


class SearchResult(BaseModel):
    query_string: str
    total_matches: int
    matches: list[SearchMatch]


class GeneDependencySummary(BaseModel):
    gene_symbol: str
    cell_line_count: int
    average_gene_effect: float
    strong_dependency_count: int
    strong_dependency_fraction: float
    normalized_score: float
    confidence: float
    dataset_release: str


class TopDependencyRow(BaseModel):
    rank: int
    cell_line_id: str
    gene_effect: float
    normalized_score: float


class TopDependenciesResult(BaseModel):
    gene_symbol: str
    total_cell_lines: int
    top_dependencies: list[TopDependencyRow]


class DatasetMetadata(BaseModel):
    dataset_path: str
    dataset_release: str
    row_count: int
    gene_count: int
