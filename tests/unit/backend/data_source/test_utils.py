"""Funções de `_utils`: datas, número do pedido, título de coluna e faixas de linhas da planilha.

Cenários:
- `normalize_date`: ano com 2 e com 4 dígitos, espaços ao redor, valor que não é data;
- `date_range`: primeiro e último dia incluídos, virada de ano, ano com 2 dígitos;
- `normalize_order_number`: sem separador assume `,0`; ponto e hífen viram vírgula;
- `normalize_header`: caixa, espaços e quebras de linha;
- `to_ranges`: linhas seguidas viram um intervalo e cada lote leva até 100 intervalos.

Fora deste arquivo: o que a planilha faz com essas funções (`test_viewmodel.py`) e a validação das
datas recebidas pela fonte de dados (`test_google_sheets.py`).
"""

import pytest

from maria_cacau.backend.data_source import _utils as utils


class TestNormalizeDate:
    @pytest.mark.parametrize(("cell", "expected"), [
        ("07/12/2026", "07/12/2026"),
        ("07/12/26", "07/12/2026"),
        ("  07/12/26 ", "07/12/2026"),
        ("01/01/27", "01/01/2027"),
    ])
    def test_valid_date_is_written_with_four_digit_year(self, cell: str, expected: str) -> None:
        """Os dois formatos da planilha chegam ao mesmo texto."""
        # Given / When
        result = utils.normalize_date(cell)

        # Then
        assert result == expected

    @pytest.mark.parametrize("cell", ["", "   ", "31/02/2026", "2026-12-07", "ontem", "07/12"])
    def test_value_that_is_not_a_date_is_none(self, cell: str) -> None:
        """Célula vazia, data impossível ou outro formato não casa com dia nenhum."""
        # Given / When
        result = utils.normalize_date(cell)

        # Then
        assert result is None


class TestDateRange:
    def test_first_and_last_day_are_included(self) -> None:
        """O período vai do primeiro ao último dia, virando o ano."""
        # Given / When
        result = utils.date_range("30/12/2026", "02/01/2027")

        # Then
        assert result == {"30/12/2026", "31/12/2026", "01/01/2027", "02/01/2027"}

    def test_two_digit_years(self) -> None:
        """Datas com ano de 2 dígitos saem com 4."""
        # Given / When
        result = utils.date_range("30/12/26", "01/01/27")

        # Then
        assert result == {"30/12/2026", "31/12/2026", "01/01/2027"}


class TestNormalizeOrderNumber:
    @pytest.mark.parametrize(("typed", "expected"), [
        ("26512", "26512,0"),
        ("26512,0", "26512,0"),
        ("26512,1", "26512,1"),
        ("26512.1", "26512,1"),
        ("26512-1", "26512,1"),
        ("  26512  ", "26512,0"),
    ])
    def test_number_gets_comma_form(self, typed: str, expected: str) -> None:
        """Sem separador vale `,0`; ponto e hífen são a vírgula da planilha."""
        # Given / When
        result = utils.normalize_order_number(typed)

        # Then
        assert result == expected


class TestNormalizeHeader:
    @pytest.mark.parametrize(("title", "expected"), [
        ("Meta Status", "meta status"),
        ("  META   DT\nENVIO ", "meta dt envio"),
        ("pedido", "pedido"),
    ])
    def test_case_and_whitespace_are_ignored(self, title: str, expected: str) -> None:
        """Caixa, espaços repetidos e quebra de linha no título não mudam a coluna."""
        # Given / When
        result = utils.normalize_header(title)

        # Then
        assert result == expected


class TestToRanges:
    def test_consecutive_rows_share_a_range(self) -> None:
        """Linhas seguidas viram um intervalo; um salto abre outro."""
        # Given / When
        result = utils.to_ranges([2, 3, 4, 7, 9, 10])

        # Then
        assert result == [["2:4", "7:7", "9:10"]]

    @pytest.mark.parametrize(("ranges", "batches"), [(100, [100]), (101, [100, 1]), (201, [100, 100, 1])])
    def test_batch_holds_up_to_100_ranges(self, ranges: int, batches: list[int]) -> None:
        """A API aceita 100 intervalos por chamada; o 101º vai para o lote seguinte."""
        # Given
        isolated_rows = [2 * n for n in range(1, ranges + 1)]

        # When
        result = utils.to_ranges(isolated_rows)

        # Then
        assert [len(batch) for batch in result] == batches
        assert result[0][0] == "2:2"
        assert result[-1][-1] == f"{2 * ranges}:{2 * ranges}"
