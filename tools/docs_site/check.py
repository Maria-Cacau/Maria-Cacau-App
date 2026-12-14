"""Confere o site: códigos de erro explicados, arquivos inteiros e links que chegam a algum lugar."""

import re
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

from .errors import Errors

_CODE = re.compile(r"""\bcode\s*=\s*["']([A-Z][A-Z_]*\d*)["']""")


class _Links(HTMLParser):
    """Destinos e âncoras de uma página."""

    def __init__(self, html: str) -> None:
        super().__init__()
        self.targets: list[str] = []
        self.anchors: set[str] = set()
        self.feed(html)

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if values.get("id"):
            self.anchors.add(values["id"])
        for name in ("href", "src"):
            if values.get(name):
                self.targets.append(values[name])


def code_problems(errors: Errors, app: Path) -> list[str]:
    """Códigos de `app` sem explicação, os que saíram dele e os explicados mais de uma vez."""
    in_app = {
        code
        for path in app.rglob("*.py")
        for code in _CODE.findall(path.read_text(encoding="utf-8"))
    }
    explained = Counter([*errors.codes, *errors.off_screen])
    return [
        *(f"{code}: not in erros.yml" for code in sorted(in_app - explained.keys())),
        *(f"{code}: not in the app" for code in sorted(explained.keys() - in_app)),
        *(f"{code}: explained twice" for code, n in explained.items() if n > 1),
    ]


def unfinished(pages: Path, output: Path) -> list[str]:
    """Arquivos de `pages` que o site não tem, ou tem pela metade."""
    missing = []
    for source in sorted(path for path in pages.rglob("*") if path.is_file()):
        relative = source.relative_to(pages)
        if source.suffix == ".md":
            built = output / relative.with_suffix(".html")
            whole = built.is_file() and built.read_text(
                encoding="utf-8"
            ).rstrip().endswith("</html>")
        else:
            built = output / relative
            whole = built.is_file() and built.stat().st_size == source.stat().st_size
        if not whole:
            missing.append(relative.as_posix())
    return missing


def broken_links(output: Path, pending: set[str]) -> list[str]:
    """Links para página, imagem ou âncora que não existe; os de `pending` ficam de fora."""
    pages = {
        path.relative_to(output).as_posix(): _Links(path.read_text(encoding="utf-8"))
        for path in output.rglob("*.html")
        if path.name != "404.html"
    }
    broken = []
    for name, page in pages.items():
        for target in page.targets:
            url = urlsplit(target)
            if url.scheme or url.netloc:
                continue
            file = unquote(url.path) or name
            if file in pending:
                continue
            anchors = pages[file].anchors if file in pages else set()
            missing_anchor = url.fragment and unquote(url.fragment) not in anchors
            if not (output / file).is_file() or missing_anchor:
                broken.append(f"{name} -> {target}")
    return broken
