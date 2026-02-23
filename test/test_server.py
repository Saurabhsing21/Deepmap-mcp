import pytest

from deepmap_mcp.create_server import create_server
from deepmap_mcp.server import mcp


def test_server_created() -> None:
    server = create_server()
    assert server is not None
    assert hasattr(server, "tool")


def test_server_module_mcp_exists() -> None:
    assert mcp is not None


@pytest.mark.asyncio
async def test_tools_have_readonly_annotations() -> None:
    server = create_server()
    tools = await server.list_tools()

    assert len(tools) == 4

    for tool in tools:
        assert tool.annotations is not None
        assert tool.annotations.readOnlyHint is True
