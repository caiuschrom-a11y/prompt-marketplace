"""prompt-marketplace CLI."""

from __future__ import annotations

from pathlib import Path

import click

from .pack import from_yaml, write_json, write_pdf, write_readme


@click.group()
def cli() -> None:
    """Prompt-pack creator + Gumroad packager."""


@cli.command()
@click.argument("spec_yaml", type=click.Path(exists=True, path_type=Path))
@click.option("--out", type=click.Path(path_type=Path), default=Path("dist"), show_default=True)
def package(spec_yaml: Path, out: Path) -> None:
    """Package a prompt-pack: JSON + PDF + README."""
    spec = from_yaml(spec_yaml)
    out.mkdir(parents=True, exist_ok=True)
    json_p = write_json(spec, out / f"{spec.name}.json")
    pdf_p = write_pdf(spec, out / f"{spec.name}.pdf")
    readme_p = write_readme(spec, out / "README.md")
    click.echo("Packaged:")
    click.echo(f"  {json_p}")
    click.echo(f"  {pdf_p}")
    click.echo(f"  {readme_p}")


if __name__ == "__main__":
    cli()
