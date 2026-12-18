"""`SummaryView`: os grupos da aba "Por Pedido" são criados só quando a aba abre, em lotes.

Cenários:
- depois de uma consulta, com a aba do período aberta, nenhum grupo de pedido existe;
- ao abrir "Por Pedido" os grupos aparecem aos poucos, em lotes, até completar a lista;
- uma nova consulta descarta o que estava criado e a aba só recria ao ser aberta de novo;
- uma nova consulta no meio da criação cancela o lote em andamento;
- limpar o resultado cancela o lote em andamento e remove os grupos;
- reabrir a aba depois de completa não recria os grupos.

Fora deste arquivo: o conteúdo de cada grupo (DS) e copiar/salvar (testes do controller).
"""

import pytest
from pytestqt.qtbot import QtBot

from maria_cacau.core.ids import ProductsTab
from maria_cacau.features.home.sub_features.summary.presentation import \
    view as view_module
from maria_cacau.features.home.sub_features.summary.presentation.view import \
    SummaryView
from tests.mocks.summary import summary_model

_DAYS = 2


@pytest.fixture
def view(qtbot: QtBot, monkeypatch: pytest.MonkeyPatch) -> SummaryView:
    monkeypatch.setattr(view_module, "_ORDER_BATCH_SIZE", 10)
    created = SummaryView()
    qtbot.addWidget(created)
    return created


def _built(view: SummaryView) -> int:
    """Grupos de pedido e faixas de dia já criados, somados nos lotes (o stretch final não conta)."""
    layout = view._orders_layout
    return sum(
        layout.itemAt(i).widget().layout().count()
        for i in range(layout.count()) if layout.itemAt(i).widget()
    )


def _complete(view: SummaryView, orders: int) -> bool:
    return _built(view) == orders + _DAYS and not view._order_timer.isActive()


class TestSummaryViewOrdersTab:
    def test_orders_are_not_built_before_the_tab_opens(self, view: SummaryView) -> None:
        """Consultar com 30 pedidos não cria nenhum grupo enquanto a aba "Por Pedido" não abre."""
        # Given
        data = summary_model(orders=30, days=_DAYS)

        # When
        view.update_data(data)

        # Then
        assert _built(view) == 0
        assert not view._order_timer.isActive()

    def test_orders_are_built_in_batches_after_the_tab_opens(
        self, view: SummaryView, qtbot: QtBot
    ) -> None:
        """Abrir a aba cria no máximo um lote por volta do event loop, até chegar a 30 pedidos + 2 faixas."""
        # Given
        view.update_data(summary_model(orders=30, days=_DAYS))

        # When
        view._tabs.set_current(ProductsTab.ORDER)
        view._build_order_batch()

        # Then
        assert _built(view) == 10
        qtbot.waitUntil(lambda: _complete(view, 30))

    def test_reopening_the_tab_does_not_rebuild(self, view: SummaryView, qtbot: QtBot) -> None:
        """Voltar para a aba depois de completa mantém os mesmos widgets."""
        # Given
        view.update_data(summary_model(orders=12, days=_DAYS))
        view._tabs.set_current(ProductsTab.ORDER)
        qtbot.waitUntil(lambda: _complete(view, 12))
        first = view._orders_layout.itemAt(0).widget()

        # When
        view._tabs.set_current(ProductsTab.PERIOD)
        view._tabs.set_current(ProductsTab.ORDER)

        # Then
        assert not view._order_timer.isActive()
        assert view._orders_layout.itemAt(0).widget() is first

    def test_new_data_discards_the_built_groups_and_rebuilds_on_open(
        self, view: SummaryView, qtbot: QtBot
    ) -> None:
        """Nova consulta zera a aba; ao abri-la de novo ela traz os pedidos da consulta nova."""
        # Given
        view.update_data(summary_model(orders=12, days=_DAYS))
        view._tabs.set_current(ProductsTab.ORDER)
        qtbot.waitUntil(lambda: _complete(view, 12))

        # When
        view.update_data(summary_model(orders=5, days=_DAYS))

        # Then
        assert _built(view) == 0
        view._tabs.set_current(ProductsTab.ORDER)
        qtbot.waitUntil(lambda: _complete(view, 5))

    def test_new_data_cancels_a_running_batch(self, view: SummaryView) -> None:
        """Nova consulta com a criação pela metade para o timer e não deixa grupo antigo para trás."""
        # Given
        view.update_data(summary_model(orders=30, days=_DAYS))
        view._tabs.set_current(ProductsTab.ORDER)
        view._build_order_batch()
        assert view._order_timer.isActive()

        # When
        view.update_data(summary_model(orders=30, days=_DAYS))

        # Then
        assert not view._order_timer.isActive()
        assert _built(view) == 0

    def test_clear_cancels_a_running_batch(self, view: SummaryView, qtbot: QtBot) -> None:
        """Limpar com a criação pela metade para o timer, esvazia a aba e nada reaparece depois."""
        # Given
        view.update_data(summary_model(orders=30, days=_DAYS))
        view._tabs.set_current(ProductsTab.ORDER)
        view._build_order_batch()

        # When
        view.clear_content()
        qtbot.wait(50)

        # Then
        assert not view._order_timer.isActive()
        assert _built(view) == 0

    def test_opening_the_tab_with_no_data_builds_nothing(self, view: SummaryView) -> None:
        """Sem consulta feita, abrir a aba não arma o timer."""
        # When
        view._on_tab_changed(ProductsTab.ORDER)

        # Then
        assert not view._order_timer.isActive()
