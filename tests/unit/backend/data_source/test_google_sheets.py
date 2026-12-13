"""`GoogleSheetsDataSource`: o que o resto do app pede da planilha, sobre a planilha falsa de teste.

Cenários:
- pronta só com credenciais e planilha, na ordem que vierem; sem uma delas, ou depois de limpar, não;
- credencial vazia e planilha em branco são recusadas e deixam a fonte como estava;
- pedidos de um dia, de um período (primeiro e último dia incluídos) e por número;
- data inválida e período invertido recusados;
- título alternativo da data chega com o nome canônico;
- gravação só nas colunas do Meta: qualquer outra coluna recusa tudo e nada é gravado.

Fora deste arquivo: o que a leitura faz por baixo (`test_viewmodel.py`), erros do Google e a cota.
"""

import pytest

from maria_cacau.backend.data_source import SheetCols, _google_sheets
from maria_cacau.backend.data_source._google_sheets import \
    GoogleSheetsDataSource
from maria_cacau.backend.data_source._viewmodel import _SheetsViewModel
from maria_cacau.backend.data_source.errors._errors import (
    CredentialsFormatError, InvalidDateFormatError, InvalidDateRangeError,
    SheetFieldNotWritableError, SheetIdInvalidError)
from tests.mocks.sheet import SheetBuilder

CREDENTIALS = {"type": "service_account"}


@pytest.fixture(autouse=True)
def no_prewarm(monkeypatch: pytest.MonkeyPatch) -> None:
    """Sem a thread de pré-aquecimento: a primeira leitura carrega o cabeçalho."""
    monkeypatch.setattr(_SheetsViewModel, "prewarm", lambda self: None)


@pytest.fixture
def source() -> GoogleSheetsDataSource:
    source = GoogleSheetsDataSource()
    source.set_credentials(CREDENTIALS)
    source.set_sheet("planilha-de-teste")
    return source


def numbers(rows: list[dict]) -> list[str]:
    return [row[SheetCols.ORDER] for row in rows if row[SheetCols.ORDER].startswith("900")]


class TestIsReady:
    def test_new_source_is_not_ready(self) -> None:
        # Given / When
        source = GoogleSheetsDataSource()

        # Then
        assert source.is_ready() is False

    @pytest.mark.parametrize("credentials_first", [True, False])
    def test_ready_with_credentials_and_sheet_in_any_order(self, credentials_first: bool) -> None:
        """A fonte fica pronta quando as duas pontas chegam, qualquer que seja a primeira."""
        # Given
        source = GoogleSheetsDataSource()

        # When
        if credentials_first:
            source.set_credentials(CREDENTIALS)
            source.set_sheet("planilha-de-teste")
        else:
            source.set_sheet("planilha-de-teste")
            source.set_credentials(CREDENTIALS)

        # Then
        assert source.is_ready() is True

    def test_credentials_alone_are_not_ready(self) -> None:
        # Given
        source = GoogleSheetsDataSource()

        # When
        source.set_credentials(CREDENTIALS)

        # Then
        assert source.is_ready() is False

    def test_sheet_alone_is_not_ready(self) -> None:
        # Given
        source = GoogleSheetsDataSource()

        # When
        source.set_sheet("planilha-de-teste")

        # Then
        assert source.is_ready() is False

    def test_clearing_credentials_makes_it_not_ready(self, source: GoogleSheetsDataSource) -> None:
        # Given / When
        source.clear_credentials()

        # Then
        assert source.is_ready() is False

    def test_clearing_sheet_makes_it_not_ready(self, source: GoogleSheetsDataSource) -> None:
        # Given / When
        source.clear_sheet()

        # Then
        assert source.is_ready() is False

    def test_credentials_given_again_after_clearing_sheet_stay_not_ready(self, source: GoogleSheetsDataSource) -> None:
        """Sem planilha escolhida, reconectar não deixa a fonte pronta."""
        # Given
        source.clear_sheet()

        # When
        source.set_credentials(CREDENTIALS)

        # Then
        assert source.is_ready() is False

    def test_empty_credentials_are_refused(self) -> None:
        # Given
        source = GoogleSheetsDataSource()
        source.set_sheet("planilha-de-teste")

        # When / Then
        with pytest.raises(CredentialsFormatError):
            source.set_credentials({})
        assert source.is_ready() is False

    @pytest.mark.parametrize("sheet_id", ["", "   "])
    def test_blank_sheet_id_is_refused(self, sheet_id: str) -> None:
        # Given
        source = GoogleSheetsDataSource()
        source.set_credentials(CREDENTIALS)

        # When / Then
        with pytest.raises(SheetIdInvalidError):
            source.set_sheet(sheet_id)
        assert source.is_ready() is False


class TestFetch:
    def test_orders_of_a_day(self, source: GoogleSheetsDataSource) -> None:
        # Given / When
        result = source.fetch_orders_by_date("08/12/2026")

        # Then
        assert numbers(result) == ["90002,0", "90003,0"]

    def test_period_includes_first_and_last_day(self, source: GoogleSheetsDataSource) -> None:
        """De 08/12 a 21/12: as pontas entram, o dia de fora de cada lado não."""
        # Given / When
        result = source.fetch_orders_by_period("08/12/2026", "21/12/2026")

        # Then
        assert numbers(result) == ["90002,0", "90003,0", "90004,0", "90005,0"]

    def test_period_of_one_day(self, source: GoogleSheetsDataSource) -> None:
        # Given / When
        result = source.fetch_orders_by_period("15/12/26", "15/12/26")

        # Then
        assert numbers(result) == ["90004,0"]

    @pytest.mark.parametrize("date", ["", "2026-12-08", "31/02/2026", "ontem"])
    def test_invalid_date_is_refused(self, source: GoogleSheetsDataSource, date: str) -> None:
        # Given / When / Then
        with pytest.raises(InvalidDateFormatError):
            source.fetch_orders_by_date(date)

    @pytest.mark.parametrize(("start", "end"), [("08/12/2026", "xx"), ("xx", "08/12/2026")])
    def test_invalid_period_date_is_refused_on_either_side(self, source: GoogleSheetsDataSource, start: str, end: str) -> None:
        # Given / When / Then
        with pytest.raises(InvalidDateFormatError):
            source.fetch_orders_by_period(start, end)

    def test_period_with_end_before_start_is_refused(self, source: GoogleSheetsDataSource) -> None:
        # Given / When / Then
        with pytest.raises(InvalidDateRangeError):
            source.fetch_orders_by_period("09/12/2026", "08/12/2026")

    def test_order_by_number_without_comma(self, source: GoogleSheetsDataSource) -> None:
        """"90004" acha o pedido "90004,0"."""
        # Given / When
        result = source.fetch_order_by_number("90004")

        # Then
        assert result[SheetCols.ORDER] == "90004,0"
        assert result[SheetCols.DELIVERY_DATE] == "15/12/2026"

    def test_alternative_date_title_arrives_with_canonical_name(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """A coluna "Data Postagem" é lida como "data" por quem consome a fonte."""
        # Given
        builder = SheetBuilder([["Pedido", "Data Postagem"], ["90001,0", "07/12/2026"]])
        monkeypatch.setattr(_google_sheets, "_create_client", lambda credentials: builder.client)
        source = GoogleSheetsDataSource()
        source.set_credentials(CREDENTIALS)
        source.set_sheet("planilha")

        # When
        result = source.fetch_orders_by_date("07/12/2026")

        # Then
        assert result == [{SheetCols.ORDER: "90001,0", SheetCols.DELIVERY_DATE: "07/12/2026"}]


    def test_alternative_date_title_arrives_with_canonical_name_by_number(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """Buscado pelo número, o pedido também chega com a coluna "data"."""
        # Given
        builder = SheetBuilder([["Pedido", "Data Postagem"], ["90001,0", "07/12/2026"]])
        monkeypatch.setattr(_google_sheets, "_create_client", lambda credentials: builder.client)
        source = GoogleSheetsDataSource()
        source.set_credentials(CREDENTIALS)
        source.set_sheet("planilha")

        # When
        result = source.fetch_order_by_number("90001")

        # Then
        assert result == {SheetCols.ORDER: "90001,0", SheetCols.DELIVERY_DATE: "07/12/2026"}


class TestUpdateOrder:
    def test_meta_columns_are_written(self, source: GoogleSheetsDataSource) -> None:
        # Given / When
        source.update_order("90004", {SheetCols.META_STATUS: "Enviado", SheetCols.META_SENT: "13/12/2026"})

        # Then
        result = source.fetch_order_by_number("90004,0")
        assert result[SheetCols.META_STATUS] == "Enviado"
        assert result[SheetCols.META_SENT] == "13/12/2026"

    @pytest.mark.parametrize("fields", [
        {SheetCols.TOTAL: "0,00"},
        {SheetCols.ORDER: "99999,0"},
        {SheetCols.META_STATUS: "Enviado", SheetCols.TOTAL: "0,00"},
    ])
    def test_other_columns_are_refused_and_nothing_is_written(self, source: GoogleSheetsDataSource, fields: dict[str, str]) -> None:
        """Basta uma coluna fora do Meta para recusar a gravação inteira."""
        # Given
        before = source.fetch_order_by_number("90004")

        # When / Then
        with pytest.raises(SheetFieldNotWritableError):
            source.update_order("90004", fields)
        assert source.fetch_order_by_number("90004") == before
