"""Helpers compartilhados pelas features do app."""

from pathlib import Path

from PyQt6.QtWidgets import QFileDialog, QWidget

from maria_cacau.assets import strings

# Formatadores


def format_int(value: int) -> str:
    """Inteiro com separador de milhar brasileiro: 6995 → "6.995"."""
    return f"{value:,}".replace(",", ".")


def format_brl(value: float) -> str:
    """Valor em reais no formato brasileiro: 1234.5 → "R$ 1.234,50"."""
    formatted = f"{value:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")
    return strings.CURRENCY_BRL.format(value=formatted)


# Arquivos


def save_text_file(
    parent: QWidget, title: str, default_name: str, file_filter: str, content: str
) -> bool:
    """Pede o destino ao usuário e grava o texto em UTF-8.

    Retorna False se o diálogo for cancelado. Erros de escrita (`OSError`) são propagados.
    """
    path, _ = QFileDialog.getSaveFileName(parent, title, default_name, file_filter)
    if not path:
        return False
    Path(path).write_text(content, encoding="utf-8")
    return True
