"""Gera maria_cacau/design_system/v6/tokens/_colors.py a partir dos JSONs DTCG.

Uso:
    python scripts/generate_color_tokens.py            # reescreve o _colors.py
    python scripts/generate_color_tokens.py --check    # sai com 1 se o _colors.py estiver desatualizado

Requer `coloraide` (dependência de dev; o app nunca importa em runtime).
"""

import json
import re
import sys
from pathlib import Path

from coloraide import Color

TOKENS_DIR = Path(__file__).resolve().parents[1] / "maria_cacau" / "design_system" / "v6" / "tokens"
SOURCE_DIR = TOKENS_DIR / "source"
OUTPUT     = TOKENS_DIR / "_colors.py"

REFERENCE_RE = re.compile(r"^\{([^{}]+)\}$")


def flatten(tree: dict, prefix: str = "") -> dict[str, dict]:
    """Percorre a árvore DTCG e devolve {caminho.pontuado: token}, na ordem declarada."""
    tokens: dict[str, dict] = {}
    for key, node in tree.items():
        path = f"{prefix}.{key}" if prefix else key
        if "$value" in node:
            tokens[path] = node
        else:
            tokens.update(flatten(node, path))
    return tokens


def to_hex(value: dict) -> str:
    if value["colorSpace"] == "srgb":
        return value["hex"].upper()
    color = Color(value["colorSpace"], value["components"]).convert("srgb")
    if not color.in_gamut():
        print(f"fora do gamut sRGB, croma reduzido: {value['components']}", file=sys.stderr)
    return color.fit("srgb", method="minde-chroma").to_string(hex=True).upper()


def target_of(tokens: dict[str, dict], reference: str) -> str:
    match = REFERENCE_RE.match(reference)
    if not match or match.group(1) not in tokens:
        raise SystemExit(f"referência não resolvida: {reference}")
    return match.group(1)


def member_name(path: str) -> str:
    return re.sub(r"[.\-]", "_", path).upper()


def render() -> str:
    primitives = flatten(json.loads((SOURCE_DIR / "color.primitive.json").read_text(encoding="utf-8")))
    semantics  = flatten(json.loads((SOURCE_DIR / "color.semantic.json").read_text(encoding="utf-8")))

    hexes = {path: to_hex(token["$value"]) for path, token in primitives.items()}
    owners: dict[str, str] = {}
    for path, hex_ in hexes.items():
        if hex_ in owners:
            raise SystemExit(f"os primitivos {owners[hex_]} e {path} resultam no mesmo hex {hex_}")
        owners[hex_] = path

    fields = {path: target_of(primitives, token["$value"]) for path, token in semantics.items()}

    lines = [
        "# Gerado por scripts/generate_color_tokens.py a partir de tokens/source/*.json. Não editar.",
        "from dataclasses import dataclass",
        "from enum import StrEnum, unique",
        "",
        "from PyQt6.QtGui import QColor",
        "",
        "",
        "@unique",
        "class _DSPalette(StrEnum):",
    ]
    lines += [f'    {member_name(path)} = "{hex_}"' for path, hex_ in hexes.items()]
    lines += [
        "",
        "",
        "@dataclass(frozen=True)",
        "class DSColorTokens:",
        '    """Único ponto de acesso a cores no app. Instanciado uma vez como COLORS."""',
        "",
    ]
    lines += [f"    {member_name(path).lower()}: QColor" for path in fields]
    lines += ["", "", "COLORS = DSColorTokens("]
    lines += [f"    {member_name(path).lower()}=QColor(_DSPalette.{member_name(target)})," for path, target in fields.items()]
    lines += [
        ")",
        "",
        "",
        "def with_alpha(color: QColor, alpha: float) -> QColor:",
        "    # Os tokens são instâncias de QColor compartilhadas: alterar uma recoloriria todo o app.",
        "    result = QColor(color)",
        "    result.setAlphaF(alpha)",
        "    return result",
        "",
        "",
        "def qss_color(color: QColor) -> str:",
        '    return f"rgba({color.red()}, {color.green()}, {color.blue()}, {color.alpha()})"',
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    content = render()
    if "--check" in sys.argv[1:]:
        if not OUTPUT.exists() or OUTPUT.read_text(encoding="utf-8") != content:
            sys.exit(f"{OUTPUT.name} desatualizado: rode scripts/generate_color_tokens.py")
        return
    OUTPUT.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
