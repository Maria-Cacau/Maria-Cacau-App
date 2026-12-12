"""Janela principal do app, aberta uma única vez por execução: o barramento, a sessão e os signals
das features são globais do processo."""

from collections.abc import Iterator

import pytest
from PyQt6.QtTest import QSignalSpy
from PyQt6.QtWidgets import QApplication

_INIT_TIMEOUT_MS = 10_000


def find_main_window():
    from maria_cacau.app.window import MainWindow

    windows = [w for w in QApplication.topLevelWidgets() if isinstance(w, MainWindow)]
    assert len(windows) == 1, f"Esperada 1 MainWindow, encontradas {len(windows)}"
    return windows[0]


@pytest.fixture(scope="session")
def main_window(qapp: QApplication, guards: object) -> Iterator[object]:
    from maria_cacau.app import AppCoordinator
    from maria_cacau.core.bus import bus
    from maria_cacau.core.session import session

    init_finished = QSignalSpy(bus.app_init_finished)
    coordinator = AppCoordinator(qapp)
    coordinator.launch()
    assert len(init_finished) or init_finished.wait(_INIT_TIMEOUT_MS), (
        "app_init_finished não foi emitido"
    )
    assert session.is_authenticated, "A inicialização do app falhou: sessão não autenticada"

    window = find_main_window()
    yield window
    window.close()
