"""Helpers compartilhados pelas features do app."""

from maria_cacau.assets import strings

# Formatadores


def format_int(value: int) -> str:
    """Inteiro com separador de milhar brasileiro: 6995 → "6.995"."""
    return f"{value:,}".replace(",", ".")


def format_brl(value: float) -> str:
    """Valor em reais no formato brasileiro: 1234.5 → "R$ 1.234,50"."""
    formatted = f"{value:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")
    return strings.CURRENCY_BRL.format(value=formatted)
