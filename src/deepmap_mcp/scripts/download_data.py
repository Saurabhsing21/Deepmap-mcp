"""Download DepMap CRISPRGeneEffect.csv into local cache."""

from __future__ import annotations

import asyncio
import csv
import io
import time
from pathlib import Path

import httpx
import typer

from deepmap_mcp.settings import settings

app = typer.Typer(help="Download DepMap CRISPRGeneEffect.csv")


def _select_csv_url(files_csv: str) -> tuple[str, str]:
    reader = csv.DictReader(io.StringIO(files_csv))
    for row in reader:
        if row.get("filename") == "CRISPRGeneEffect.csv":
            return row.get("url", ""), row.get("release", "unknown")
    raise ValueError("CRISPRGeneEffect.csv was not found in DepMap files index")


async def _download(dataset_path: Path) -> None:
    headers = {"User-Agent": "deepmap-mcp/0.1.0"}

    async with httpx.AsyncClient(timeout=30.0, follow_redirects=True) as client:
        index_response = await client.get(settings.files_api_url, headers=headers)
        index_response.raise_for_status()
        csv_url, release = _select_csv_url(index_response.text)

        if not csv_url:
            raise ValueError("DepMap files index returned an empty URL for CRISPRGeneEffect.csv")

        dataset_path.parent.mkdir(parents=True, exist_ok=True)
        started_at = time.perf_counter()
        downloaded = 0

        typer.echo(f"Release: {release}")
        typer.echo(f"Downloading to: {dataset_path}")

        async with client.stream("GET", csv_url, headers=headers, timeout=300.0) as stream:
            stream.raise_for_status()
            total = int(stream.headers.get("content-length", 0))

            with dataset_path.open("wb") as handle:
                async for chunk in stream.aiter_bytes(chunk_size=1024 * 64):
                    handle.write(chunk)
                    downloaded += len(chunk)
                    if total > 0:
                        percent = downloaded * 100 / total
                        typer.echo(
                            f"\r{percent:5.1f}% ({downloaded / 1024 / 1024:7.1f} MB)",
                            nl=False,
                        )

        elapsed = time.perf_counter() - started_at
        typer.echo("")
        typer.echo(f"Done in {elapsed:.1f}s")
        typer.echo(f"Saved dataset: {dataset_path}")


@app.callback(invoke_without_command=True)
def download_command(
    dataset_path: str = typer.Option(str(settings.dataset_path), "--dataset", help="Output path for CSV"),
) -> None:
    """Download the DepMap CRISPR dataset."""
    asyncio.run(_download(Path(dataset_path).expanduser().resolve()))


def main() -> None:
    """Script entrypoint used by project scripts."""
    app()


if __name__ == "__main__":
    main()
