"""`MetaConversionUseCase`: o "hoje" da janela de 7 dias é o dia da loja.

Cenários:
- 23h30 em São Paulo (já é o dia seguinte em UTC): pagamento no 7º dia ainda envia, no 8º não;
- 00h30 em São Paulo: o mesmo pagamento do 7º dia passa a vencido.
"""

from datetime import UTC, datetime

import pytest

from maria_cacau.features.home.sub_features.meta_conversion.domain import \
    use_case as use_case_module
from maria_cacau.features.home.sub_features.meta_conversion.domain.use_case import \
    MetaConversionUseCase
from tests.mocks.clock import frozen_datetime
from tests.mocks.orders import conversion_order


class TestMetaConversionUseCaseShopDay:
    @pytest.mark.parametrize(("instant", "payment", "can_send"), [
        (datetime(2026, 12, 14, 2, 30, tzinfo=UTC), "06/12/2026", True),
        (datetime(2026, 12, 14, 2, 30, tzinfo=UTC), "05/12/2026", False),
        (datetime(2026, 12, 14, 3, 30, tzinfo=UTC), "06/12/2026", False),
    ])
    def test_can_send_follows_the_shop_day(
        self, monkeypatch: pytest.MonkeyPatch,
        instant: datetime, payment: str, can_send: bool,
    ) -> None:
        """A tela libera o envio conforme o dia em São Paulo, não o da máquina."""
        # Given
        monkeypatch.setattr(use_case_module, "datetime", frozen_datetime(instant))
        use_case = MetaConversionUseCase()
        order = conversion_order(first_payment_date=payment)
        monkeypatch.setattr(use_case.repository, "get_order", lambda number: order)

        # When
        screen = use_case.get_order(order.number)

        # Then
        assert screen.can_send is can_send
