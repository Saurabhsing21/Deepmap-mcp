"""Tool for dataset metadata."""

from deepmap_mcp.client import get_client
from deepmap_mcp.model import DatasetMetadata


async def get_depmap_dataset_metadata() -> DatasetMetadata:
    """Return dataset location and shape metadata."""
    return get_client().get_dataset_metadata()
