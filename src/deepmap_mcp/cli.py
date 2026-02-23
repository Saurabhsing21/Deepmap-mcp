"""CLI entrypoint for running the MCP server."""

import asyncio
import os
import sys
from typing import Annotated

import typer

from deepmap_mcp import __version__
from deepmap_mcp.create_server import create_server
from deepmap_mcp.settings import settings
from deepmap_mcp.types import TransportType

app = typer.Typer(help=f"DepMap MCP server {__version__}")


def _supports_color() -> bool:
    return sys.stderr.isatty() and os.getenv("NO_COLOR") is None and os.getenv("TERM") != "dumb"


def _startup_banner() -> str:
    if _supports_color():
        bold = "\033[1m"
        cyan = "\033[96m"
        green = "\033[92m"
        yellow = "\033[93m"
        reset = "\033[0m"
        return (
            f"{bold}{cyan}DeepMap MCP{reset}  {green}Agent4Target Edition{reset}\n"
            f"{yellow}Read-only DepMap dependency evidence server{reset}\n"
            f"version: {__version__}"
        )
    return (
        "DeepMap MCP | Agent4Target Edition\n"
        "Read-only DepMap dependency evidence server\n"
        f"version: {__version__}"
    )


def _version_callback(value: bool) -> None:
    if value:
        typer.echo(f"deepmap-mcp {__version__}")
        raise typer.Exit


def _list_tools_callback(value: bool) -> None:
    if value:
        server = create_server()
        tools = asyncio.run(server.list_tools())
        for tool in tools:
            name = tool.name
            description = (tool.description or "").split("\n")[0].strip()
            typer.echo(f"- {name}: {description}")
        raise typer.Exit


@app.callback(invoke_without_command=True)
def root(
    version: Annotated[
        bool | None,
        typer.Option("--version", callback=_version_callback, is_eager=True),
    ] = None,
    list_tools: Annotated[
        bool | None,
        typer.Option("--list-tools", callback=_list_tools_callback, is_eager=True),
    ] = None,
    server_name: Annotated[str | None, typer.Option("--name", help="Server display name")] = settings.server_name,
    transport: Annotated[TransportType | None, typer.Option("--transport", help="Transport type")] = settings.transport,
    http_host: Annotated[str | None, typer.Option("--host", help="HTTP bind host")] = settings.http_host,
    http_port: Annotated[int | None, typer.Option("--port", help="HTTP bind port")] = settings.http_port,
    dataset_path: Annotated[str | None, typer.Option("--dataset", help="Path to CRISPRGeneEffect.csv")] = str(
        settings.dataset_path
    ),
) -> None:
    """Run server using selected transport."""
    typer.echo(_startup_banner(), err=True)

    settings.update(
        server_name=server_name,
        transport=transport,
        http_host=http_host,
        http_port=http_port,
        dataset_path=dataset_path,
    )

    server = create_server()

    try:
        if settings.transport == TransportType.HTTP:
            server.run(transport="streamable-http")
        else:
            server.run(transport=settings.transport.value)
    except KeyboardInterrupt:
        pass
    except asyncio.CancelledError:
        pass


def main() -> None:
    app()


if __name__ == "__main__":
    main()
