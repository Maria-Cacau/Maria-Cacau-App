"""`validate`: regra dos 7 dias do envio para a Meta, no backend, e a concordância com a tela.

Cenários de `validate`:
- pagamento hoje, no 7º dia, no 8º dia e em data futura (fronteiras da janela);
- datas nos dois formatos da planilha, com espaços ao redor;
- data ausente, vazia ou inválida: `NoPaymentDateError`;
- "hoje" no fuso da loja perto da meia-noite, com a máquina em outro fuso.

Cenário de concordância:
- backend e tela decidem igual nas fronteiras de 7 e 8 dias.

Fora deste arquivo: contato, pedido ignorado e total zerado (regras do envio, ficam na frente da
Meta) e o evento enviado.
"""

from datetime import UTC, date, datetime

import pytest

from maria_cacau.backend.data_source import PaymentCols
from maria_cacau.backend.features.orders.subfeatures.conversion import \
    validation
from maria_cacau.backend.features.orders.subfeatures.conversion.errors import (
    NoPaymentDateError, OutsideWindowError)
from maria_cacau.backend.features.orders.subfeatures.conversion.validation import \
    validate
from maria_cacau.backend.utils import TIMEZONE
from maria_cacau.features.home.sub_features.meta_conversion.domain.models import \
    ConversionState
from tests.mocks.clock import days_ago, frozen_datetime
from tests.mocks.orders import conversion_order, sheet_order

TODAY = date(2026, 12, 13)
NOW = datetime(2026, 12, 13, 12, 0, tzinfo=TIMEZONE)


class TestValidateWindow:
    @pytest.mark.parametrize("fmt", ["%d/%m/%Y", "%d/%m/%y"])
    @pytest.mark.parametrize(("age", "accepted"), [(0, True), (7, True), (8, False), (-1, True), (-8, True)])
    def test_window_boundaries(self, age: int, accepted: bool, fmt: str) -> None:
        """O pagamento vale até o 7º dia; do 8º em diante o envio é barrado."""
        # Given
        order = sheet_order(days_ago(TODAY, age, fmt))

        # When / Then
        if accepted:
            validate(order, now=NOW)
        else:
            with pytest.raises(OutsideWindowError):
                validate(order, now=NOW)

    def test_date_with_surrounding_spaces_is_accepted(self) -> None:
        """A célula da planilha pode vir com espaços; a data continua valendo."""
        # Given
        order = sheet_order(f" {days_ago(TODAY, 7)} ")

        # When / Then
        validate(order, now=NOW)

    @pytest.mark.parametrize("payment", ["", "   ", "2026-12-13", "31/02/2026", "ontem"])
    def test_invalid_payment_date_is_rejected(self, payment: str) -> None:
        """Sem data legível não há como contar a janela."""
        # Given
        order = sheet_order(payment)

        # When / Then
        with pytest.raises(NoPaymentDateError):
            validate(order, now=NOW)

    def test_missing_payment_column_is_rejected(self) -> None:
        """Pedido sem a coluna da data se comporta como data vazia."""
        # Given
        order = sheet_order()
        del order[PaymentCols.DATE.slot(1)]

        # When / Then
        with pytest.raises(NoPaymentDateError):
            validate(order, now=NOW)


class TestValidateShopTimezone:
    @pytest.mark.parametrize(("instant", "payment", "accepted"), [
        (datetime(2026, 12, 14, 2, 30, tzinfo=UTC), "06/12/2026", True),
        (datetime(2026, 12, 14, 2, 30, tzinfo=UTC), "05/12/2026", False),
        (datetime(2026, 12, 14, 3, 30, tzinfo=UTC), "06/12/2026", False),
    ])
    def test_today_is_the_shop_day_not_the_machine_day(
        self, monkeypatch: pytest.MonkeyPatch,
        instant: datetime, payment: str, accepted: bool,
    ) -> None:
        """23h30 em São Paulo já é o dia seguinte em UTC: a janela conta o dia da loja."""
        # Given
        monkeypatch.setattr(validation, "datetime", frozen_datetime(instant))
        order = sheet_order(payment)

        # When / Then
        if accepted:
            validate(order)
        else:
            with pytest.raises(OutsideWindowError):
                validate(order)


class TestValidateAgreesWithFront:
    @pytest.mark.parametrize("age", [7, 8])
    def test_same_window_decision(self, age: int) -> None:
        """Tela e backend contam a janela igual: o que a tela libera, o backend aceita."""
        # Given
        payment = days_ago(TODAY, age)
        front_allows = conversion_order(first_payment_date=payment).state(TODAY) is ConversionState.READY

        # When
        try:
            validate(sheet_order(payment), now=NOW)
            backend_allows = True
        except OutsideWindowError:
            backend_allows = False

        # Then
        assert front_allows is backend_allows
