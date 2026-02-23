# DeepMap MCP Project Plan

## Goal
Publish `deepmap-mcp` as a stable, open-source MCP server for read-only DepMap dependency evidence retrieval.

## Version Roadmap

### v0.1.0 (Current MVP)
- Scope:
  - `search_depmap_gene`
  - `get_depmap_gene_dependency_summary`
  - `get_depmap_top_cell_line_dependencies`
  - `get_depmap_dataset_metadata`
- Quality bar:
  - Unit and server tests passing
  - CLI tool discovery working
  - Docker image builds
  - CI and release workflow files in place

### v0.2.0 (Stability + UX)
- Add stricter input validation and clearer actionable errors.
- Add explicit dataset release reporting in all evidence responses.
- Add benchmark script for cold-load and warm-cache latency.
- Add smoke test script for MCP Inspector and local client integration.

### v0.3.0 (Data Operations)
- Add dataset integrity checks (file hash, expected columns).
- Add safe dataset refresh helper with backup/rollback behavior.
- Add optional lightweight index cache for faster symbol lookup on large datasets.

### v0.4.0 (Observability + Reliability)
- Add structured request logging with optional correlation IDs.
- Add health/status endpoint details for HTTP mode.
- Add resilience tests for malformed CSV and missing-column scenarios.

### v0.5.0 (Packaging Hardening)
- Publish signed release artifacts.
- Add TestPyPI stage before PyPI promotion.
- Add compatibility matrix tests for Python 3.10-3.12.

### v1.0.0 (Production GA)
- Freeze public tool contracts.
- Publish migration guide from pre-1.0 versions.
- Define support policy and deprecation policy.
- Validate against at least two MCP clients in CI smoke checks.

## Release Checklist (Every Tag)
1. Run `ruff` and full test suite.
2. Run `--list-tools` and verify tool names/descriptions.
3. Verify README quick-start from clean environment.
4. Build package and Docker image locally.
5. Tag release (`vX.Y.Z`) and monitor release workflow.
