"""`SummaryController.handle_report_generated`: registro da consulta e cronômetro.

Cenários:
- resposta depois de uma consulta pedida: o log leva a duração e o cronômetro zera;
- segunda resposta sem nova consulta (cronômetro vazio): não levanta e a duração fica vazia;
- copiar e salvar o relatório com a aba "Por Pedido" nunca aberta: o texto sai do resumo, não dos widgets.

Fora deste arquivo: o texto do relatório (casos de uso) e a tela (testes de tela).
"""

from pathlib import Path
from types import SimpleNamespace

import pytest
from PyQt6.QtWidgets import QApplication
from pytestqt.qtbot import QtBot

from maria_cacau.features.home.sub_features.summary.presentation import \
    controller as controller_module
from maria_cacau.features.home.sub_features.summary.presentation.controller import \
    SummaryController
from maria_cacau.features.home.sub_features.summary.presentation.view import \
    SummaryView
from tests.mocks.observability import LogSpy, spy_log
from tests.mocks.summary import summary_model
from tests.support.system import SaveDialog


class _View:
    def update_data(self, data: object) -> None:
        pass


@pytest.fixture
def log(monkeypatch: pytest.MonkeyPatch) -> LogSpy:
    return spy_log(monkeypatch)


def _controller(start_time: float | None) -> SummaryController:
    controller = object.__new__(SummaryController)
    controller.view = _View()
    controller._summary = None
    controller._start_time = start_time
    return controller


_DATA = SimpleNamespace(start="01/01/2026", end="02/01/2026", date="01/01/2026")


class TestSummaryControllerQueryLog:
    def test_response_logs_the_duration_and_resets_the_timer(
        self, log: LogSpy, monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """Com a consulta pedida às 10.0 e a resposta às 12.34, a duração é 2.3 s."""
        # Given
        monkeypatch.setattr(controller_module.time, "time", lambda: 12.34)
        controller = _controller(10.0)

        # When
        controller.handle_report_generated(_DATA)

        # Then
        assert log.calls[0][1]["duration_s"] == 2.3
        assert controller._start_time is None

    def test_second_response_without_a_new_query_does_not_raise(self, log: LogSpy) -> None:
        """Sem cronômetro (resposta repetida), o resumo é atualizado e a duração fica vazia."""
        # Given
        controller = _controller(None)

        # When
        controller.handle_report_generated(_DATA)

        # Then
        assert controller._summary is _DATA
        assert log.calls[0][1]["duration_s"] is None


class TestSummaryControllerReportWithoutOrdersTab:
    @pytest.fixture
    def controller(self, qtbot: QtBot, log: LogSpy) -> SummaryController:
        view = SummaryView()
        qtbot.addWidget(view)
        controller = object.__new__(SummaryController)
        controller.view = view
        controller._summary = None
        controller._start_time = None
        controller.handle_report_generated(summary_model(orders=30, report="Texto do relatório"))
        assert view._order_widgets is None
        return controller

    def test_copy_does_not_need_the_orders_tab(
        self, controller: SummaryController, clipboard: QApplication
    ) -> None:
        """Com os grupos de pedido nunca criados, copiar leva o texto do relatório inteiro."""
        # When
        controller.on_copy_report()

        # Then
        assert clipboard.text() == "Texto do relatório"
        assert controller.view._order_widgets is None

    def test_save_does_not_need_the_orders_tab(
        self, controller: SummaryController, save_dialog: SaveDialog, tmp_path: Path
    ) -> None:
        """Com os grupos de pedido nunca criados, salvar grava o texto do relatório inteiro."""
        # Given
        target = tmp_path / "relatorio.txt"
        save_dialog.choose(target)

        # When
        controller.on_save_report()

        # Then
        assert target.read_text(encoding="utf-8") == "Texto do relatório"
        assert controller.view._order_widgets is None
