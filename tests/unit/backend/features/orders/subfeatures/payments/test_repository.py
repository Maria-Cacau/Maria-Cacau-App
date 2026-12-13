"""`PaymentsRepository`: pedidos de uma data com os valores numéricos convertidos.

Cenários:
- a data chega à planilha; sem pedidos, DataFrame vazio;
- "quanto falta pagar" no formato brasileiro, negativo, vazio e texto viram número (texto e vazio, zero);
- valores de produto e de parcela também convertidos.

Fora deste arquivo: o filtro de pendentes (serviço); a conversão completa dos demais campos está no
teste do repositório de pedidos.
"""

import pytest

from maria_cacau.backend.data_source import PaymentCols, ProductCols, SheetCols
from maria_cacau.backend.features.orders.subfeatures.payments import \
    repository as repository_module
from maria_cacau.backend.features.orders.subfeatures.payments.repository import \
    PaymentsRepository
from tests.mocks.reports import SpySheet


def _frame(monkeypatch: pytest.MonkeyPatch, rows: list[dict]):
    sheet = SpySheet(rows=rows)
    monkeypatch.setattr(repository_module, "data_source", sheet)
    return PaymentsRepository().get_by_date("06/12/2026"), sheet


class TestPaymentsRepository:
    def test_asks_the_sheet_for_the_date(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """A data chega à planilha."""
        # When
        _, sheet = _frame(monkeypatch, [{SheetCols.ORDER: "1"}])

        # Then
        assert sheet.calls == [("date", "06/12/2026")]

    def test_no_orders_gives_an_empty_frame(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """Data sem pedidos devolve DataFrame vazio."""
        # When
        frame, _ = _frame(monkeypatch, [])

        # Then
        assert frame.empty

    def test_pendent_amount_conversion(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """Milhar com ponto, vírgula decimal, negativo, vazio e texto."""
        # Given
        amounts = ["1.234,50", "0,01", "-5,00", "", "abc"]

        # When
        frame, _ = _frame(monkeypatch, [{SheetCols.AMOUNT_PENDENT: a} for a in amounts])

        # Then
        assert list(frame[SheetCols.AMOUNT_PENDENT]) == [1234.5, 0.01, -5.0, 0.0, 0.0]

    def test_product_and_payment_values_are_converted(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """Quantidade, preço e valor da parcela também viram número."""
        # Given
        row = {
            ProductCols.QTY.slot(2): "4", ProductCols.PRICE.slot(2): "9,90",
            PaymentCols.AMOUNT.slot(3): "1.000,00", SheetCols.ORDER: "7,0",
        }

        # When
        frame, _ = _frame(monkeypatch, [row])

        # Then
        assert frame.iloc[0].to_dict() == {
            ProductCols.QTY.slot(2): 4.0, ProductCols.PRICE.slot(2): 9.9,
            PaymentCols.AMOUNT.slot(3): 1000.0, SheetCols.ORDER: "7,0",
        }
