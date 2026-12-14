"""Preenche os modelos de HTML de `templates`."""

from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined

from .content import Site

_ENVIRONMENT = Environment(
    loader=FileSystemLoader(Path(__file__).parent / "templates"),
    autoescape=True,
    undefined=StrictUndefined,
    trim_blocks=True,
    lstrip_blocks=True,
)


def render(template: str, site: Site) -> str:
    """`template` com os dados do site."""
    return _ENVIRONMENT.get_template(template).render(site=site)
