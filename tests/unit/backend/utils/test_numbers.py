"""`normalize_decimal`: dinheiro no formato brasileiro vira número que o Python lê.

Cenários:
- vírgula decimal, com e sem separador de milhar (um ou mais pontos).

Fora deste arquivo: a conversão para `float` e a formatação de volta para a tela.
"""

import pytest

from maria_cacau.backend.utils import normalize_decimal


class TestNormalizeDecimal:
    @pytest.mark.parametrize(("cell", "expected"), [
        ("99,90", "99.90"),
        ("0,00", "0.00"),
        ("1.234,56", "1234.56"),
        ("1.234.567,89", "1234567.89"),
        ("25", "25"),
    ])
    def test_brazilian_money_becomes_english_decimal(self, cell: str, expected: str) -> None:
        """O ponto é milhar e a vírgula é decimal."""
        # Given / When
        result = normalize_decimal(cell)

        # Then
        assert result == expected
