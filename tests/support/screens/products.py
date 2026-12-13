"""Tela de Produtos (resumo por período)."""

from datetime import date

import pytest
from mc_designsystem.components import DSDateInput, DSEmptyState, DSLabel
from mc_designsystem.helpers import DSIdentifierPart, ds_part_name
from pytestqt.qtbot import QtBot

from maria_cacau.core.ids import ProductsId
from maria_cacau.features.home.sub_features.summary.domain.signals import \
    signals

from ._screen import Screen

_QUERY_TIMEOUT_MS = 5_000


class ProductsScreen(Screen):
    def set_period(self, start: date, end: date) -> None:
        self.find(DSDateInput, ProductsId.DATE_START).set_date(start)
        self.find(DSDateInput, ProductsId.DATE_END).set_date(end)

    def query(self) -> None:
        with self._qtbot.waitSignal(signals.report_generated, timeout=_QUERY_TIMEOUT_MS):
            self.click(ProductsId.QUERY)

    def clear(self) -> None:
        self.click(ProductsId.CLEAR)

    @property
    def is_empty(self) -> bool:
        return self.find(DSEmptyState, ProductsId.EMPTY_STATE).isVisible()

    @property
    def orders_count(self) -> str:
        return self._stat_value(ProductsId.STAT_ORDERS)

    @property
    def items_count(self) -> str:
        return self._stat_value(ProductsId.STAT_ITEMS)

    @property
    def unique_count(self) -> str:
        return self._stat_value(ProductsId.STAT_UNIQUE)

    def _stat_value(self, stat: ProductsId) -> str:
        return self.find(DSLabel, ds_part_name(stat, DSIdentifierPart.VALUE)).text()


@pytest.fixture
def products(qtbot: QtBot, main_window) -> ProductsScreen:
    screen = ProductsScreen(qtbot, main_window)
    screen.clear()
    return screen
