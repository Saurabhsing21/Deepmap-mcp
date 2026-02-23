"""Client for loading and querying DepMap CRISPR gene effect data."""

from __future__ import annotations

import re
from pathlib import Path

import pandas as pd

from deepmap_mcp.model.result import (
    DatasetMetadata,
    GeneDependencySummary,
    SearchMatch,
    SearchResult,
    TopDependenciesResult,
    TopDependencyRow,
)
from deepmap_mcp.settings import settings


class DepMapClient:
    """Read-only interface over a local DepMap CSV cache."""

    def __init__(self, dataset_path: Path, release_label: str) -> None:
        self.dataset_path = dataset_path
        self.release_label = release_label
        self._df: pd.DataFrame | None = None
        self._symbol_to_column: dict[str, str] = {}

    def _normalize_column_symbol(self, column_name: str) -> str:
        match = re.match(r"^\s*([A-Za-z0-9_.-]+)", column_name)
        if match:
            return match.group(1).upper()
        return column_name.strip().upper()

    def _ensure_loaded(self) -> None:
        if self._df is not None:
            return

        if not self.dataset_path.exists():
            raise FileNotFoundError(
                "DepMap dataset was not found. Run `deepmap-mcp-download-data` first. "
                f"Expected file: {self.dataset_path}"
            )

        self._df = pd.read_csv(self.dataset_path, index_col=0)
        self._symbol_to_column = {}
        for column_name in self._df.columns:
            symbol = self._normalize_column_symbol(str(column_name))
            self._symbol_to_column[symbol] = str(column_name)

    def _series_for_gene(self, gene_symbol: str) -> tuple[str, pd.Series]:
        self._ensure_loaded()
        symbol = gene_symbol.strip().upper()
        column_name = self._symbol_to_column.get(symbol)
        if column_name is None:
            raise ValueError(f"Gene '{gene_symbol}' was not found in the DepMap dataset")

        assert self._df is not None
        series = self._df[column_name].dropna()
        if series.empty:
            raise ValueError(f"No non-null cell-line data is available for gene '{gene_symbol}'")

        return symbol, series

    def search_gene(self, query_string: str, limit: int = 10) -> SearchResult:
        self._ensure_loaded()
        query = query_string.strip().upper()
        if not query:
            raise ValueError("query_string must not be empty")

        matches: list[SearchMatch] = []
        for symbol, column_name in self._symbol_to_column.items():
            if query in symbol:
                matches.append(SearchMatch(symbol=symbol, column_name=column_name))

        matches.sort(key=lambda item: (not item.symbol.startswith(query), item.symbol))
        return SearchResult(query_string=query_string, total_matches=len(matches), matches=matches[:limit])

    def get_gene_dependency_summary(self, gene_symbol: str) -> GeneDependencySummary:
        normalized_symbol, series = self._series_for_gene(gene_symbol)

        cell_line_count = int(series.count())
        average_gene_effect = float(series.mean())
        strong_dependency_count = int((series <= -0.5).sum())
        strong_dependency_fraction = strong_dependency_count / cell_line_count

        normalized_score = max(0.0, min(1.0, (1.5 - average_gene_effect) / 3.0))
        confidence = min(
            0.95,
            0.5 + min(cell_line_count / 1000, 0.3) + min(strong_dependency_fraction * 0.3, 0.15),
        )

        return GeneDependencySummary(
            gene_symbol=normalized_symbol,
            cell_line_count=cell_line_count,
            average_gene_effect=round(average_gene_effect, 6),
            strong_dependency_count=strong_dependency_count,
            strong_dependency_fraction=round(strong_dependency_fraction, 6),
            normalized_score=round(normalized_score, 6),
            confidence=round(confidence, 6),
            dataset_release=self.release_label,
        )

    def get_top_cell_line_dependencies(self, gene_symbol: str, limit: int = 10) -> TopDependenciesResult:
        normalized_symbol, series = self._series_for_gene(gene_symbol)
        strongest = series.nsmallest(limit)

        rows: list[TopDependencyRow] = []
        for rank, (cell_line_id, gene_effect) in enumerate(strongest.items(), start=1):
            effect_value = float(gene_effect)
            normalized_score = max(0.0, min(1.0, (1.5 - effect_value) / 3.0))
            rows.append(
                TopDependencyRow(
                    rank=rank,
                    cell_line_id=str(cell_line_id),
                    gene_effect=round(effect_value, 6),
                    normalized_score=round(normalized_score, 6),
                )
            )

        return TopDependenciesResult(
            gene_symbol=normalized_symbol,
            total_cell_lines=int(series.count()),
            top_dependencies=rows,
        )

    def get_dataset_metadata(self) -> DatasetMetadata:
        self._ensure_loaded()
        assert self._df is not None
        return DatasetMetadata(
            dataset_path=str(self.dataset_path),
            dataset_release=self.release_label,
            row_count=int(self._df.shape[0]),
            gene_count=int(self._df.shape[1]),
        )


_client: DepMapClient | None = None


def get_client() -> DepMapClient:
    """Return a process-level singleton client."""
    global _client
    if _client is None:
        _client = DepMapClient(settings.dataset_path, settings.dataset_release_label)
    return _client
