"""`normalize_phone`: só dígitos, com o código do país.

Cenários:
- formatação (espaços, hífen, parênteses, +) removida;
- número sem o 55 ganha o 55; número com o 55 não ganha de novo;
- nunca acrescenta o nono dígito;
- vazio vira só o código do país.

Fora deste arquivo: o descarte do telefone vazio antes do hash (normalizer da Meta).
"""

import pytest

from maria_cacau.backend.utils import normalize_phone


class TestNormalizePhone:
    @pytest.mark.parametrize(("raw", "expected"), [
        ("11 90000-0001", "5511900000001"),
        ("(11) 90000-0001", "5511900000001"),
        ("+55 11 90000-0001", "5511900000001"),
        ("5511900000001", "5511900000001"),
        ("11900000001", "5511900000001"),
        ("51 99999-0000", "5551999990000"),
        ("+55 54 99999-0000", "5554999990000"),
    ])
    def test_digits_with_country_code(self, raw: str, expected: str) -> None:
        """A Meta pede só dígitos e com o código do país."""
        # Given / When
        phone = normalize_phone(raw)

        # Then
        assert phone == expected

    @pytest.mark.parametrize(("raw", "expected"), [
        ("11 8888-7777", "551188887777"),
        ("31 9999-8888", "553199998888"),
    ])
    def test_never_adds_the_ninth_digit(self, raw: str, expected: str) -> None:
        """Número fixo ou de DDD sem nono dígito fica como está registrado."""
        # Given / When
        phone = normalize_phone(raw)

        # Then
        assert phone == expected

    @pytest.mark.parametrize("raw", ["", "   ", "sem telefone"])
    def test_without_digits_only_the_country_code_remains(self, raw: str) -> None:
        """Sem dígito algum sobra o 55, que o normalizer da Meta descarta."""
        # Given / When
        phone = normalize_phone(raw)

        # Then
        assert phone == "55"

    @pytest.mark.xfail(strict=True, raises=AssertionError, reason="DDD 55 (Santa Maria, RS) é lido como código do país")
    def test_area_code_55_still_gets_the_country_code(self) -> None:
        """Cliente do DDD 55 sem o código do país precisa ganhar o 55 na frente."""
        # Given / When
        phone = normalize_phone("(55) 99999-0000")

        # Then
        assert phone == "5555999990000"
