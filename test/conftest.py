from pathlib import Path

import pytest

from deepmap_mcp.settings import settings


@pytest.fixture(autouse=True)
def configure_fixture_dataset(monkeypatch: pytest.MonkeyPatch) -> None:
    dataset = Path(__file__).resolve().parent / "fixtures" / "CRISPRGeneEffect.csv"
    settings.update(dataset_path=dataset, dataset_release_label="fixture-release")

    import deepmap_mcp.client.depmap as depmap_module

    depmap_module._client = None
    yield
    depmap_module._client = None
