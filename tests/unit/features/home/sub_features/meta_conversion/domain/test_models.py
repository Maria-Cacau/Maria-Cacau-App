"""`ConversionOrderModel`: estado do pedido na tela da Meta e leitura da data de pagamento.

Cenários de `state`:
- pagamento hoje, no 7º dia, no 8º dia e em data futura (fronteiras da janela);
- datas nos dois formatos da planilha (dd/mm/aaaa e dd/mm/aa);
- data ausente ou inválida sem contato válido: dados faltando;
- janela vence a falta de contato; pedido já tratado vence tudo.

Cenários de `payment_day`:
- os dois formatos devolvem o mesmo dia;
- vazio, nulo, outro formato e dia inexistente devolvem `None`.
"""

from datetime import date

import pytest

from maria_cacau.features.home.sub_features.meta_conversion.domain.models import \
    ConversionState
from tests.mocks.clock import days_ago
from tests.mocks.orders import conversion_order

TODAY = date(2026, 12, 13)


class TestConversionOrderModelState:
    @pytest.mark.parametrize("fmt", ["%d/%m/%Y", "%d/%m/%y"])
    @pytest.mark.parametrize(("age", "expected"), [
        (0, ConversionState.READY),
        (7, ConversionState.READY),
        (8, ConversionState.OUTSIDE_WINDOW),
        (-1, ConversionState.READY),
    ])
    def test_window_boundaries(self, age: int, expected: ConversionState, fmt: str) -> None:
        """O pagamento vale até o 7º dia; do 8º em diante a Meta não aceita mais."""
        # Given
        order = conversion_order(first_payment_date=days_ago(TODAY, age, fmt))

        # When
        state = order.state(TODAY)

        # Then
        assert state is expected

    @pytest.mark.parametrize("payment", [None, "", "2026-12-13", "31/02/2026", "ontem"])
    def test_missing_state_without_valid_payment_date(self, payment: str | None) -> None:
        """Sem data de pagamento legível o envio falharia: faltam dados."""
        # Given
        order = conversion_order(first_payment_date=payment)

        # When
        state = order.state(TODAY)

        # Then
        assert state is ConversionState.MISSING_DATA

    def test_missing_state_without_phone_and_email(self) -> None:
        """Sem telefone e sem e-mail o pedido dentro da janela ainda não pode ser enviado."""
        # Given
        order = conversion_order(customer_phone=None, customer_email=None)

        # When
        state = order.state(TODAY)

        # Then
        assert state is ConversionState.MISSING_DATA

    def test_window_wins_over_missing_contact(self) -> None:
        """Fora da janela, o aviso é o do prazo, não o da falta de contato."""
        # Given
        order = conversion_order(
            first_payment_date=days_ago(TODAY, 8), customer_phone=None, customer_email=None,
        )

        # When
        state = order.state(TODAY)

        # Then
        assert state is ConversionState.OUTSIDE_WINDOW

    def test_handled_wins_over_expired_window(self) -> None:
        """Pedido com `Meta Status` preenchido já foi tratado, mesmo vencido."""
        # Given
        order = conversion_order(first_payment_date=days_ago(TODAY, 30), meta_status="Enviado")

        # When
        state = order.state(TODAY)

        # Then
        assert state is ConversionState.HANDLED


class TestConversionOrderModelPaymentDay:
    @pytest.mark.parametrize("raw", ["13/12/2026", "13/12/26"])
    def test_both_formats_give_the_same_day(self, raw: str) -> None:
        """A planilha mistura ano com 4 e com 2 dígitos."""
        # Given
        order = conversion_order(first_payment_date=raw)

        # When
        day = order.payment_day()

        # Then
        assert day == date(2026, 12, 13)

    @pytest.mark.parametrize("raw", [None, "", "2026-12-13", "31/02/2026", "13/12"])
    def test_none_for_missing_or_invalid_date(self, raw: str | None) -> None:
        """Data ausente ou fora dos dois formatos não vira dia."""
        # Given
        order = conversion_order(first_payment_date=raw)

        # When
        day = order.payment_day()

        # Then
        assert day is None
