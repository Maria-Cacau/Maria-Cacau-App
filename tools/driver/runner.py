"""Processo do app: confere o isolamento, sobe o app, a janela de 1240x800 e o servidor do driver.

Entrada: `python -m tools.driver.runner --session-dir <pasta>`; quem inicia é o `open`, sempre sob o
perfil de sandbox. Nada de `maria_cacau` é importado antes de o isolamento ser conferido."""

import argparse
import os
import sys
from pathlib import Path

from . import data_mode, isolation, session
from .actions import WINDOW_SIZE, Driver
from .protocol import DriverError
from .server import DriverServer
from .waiting import RequestTracker, Settler


def _check_isolation(directory: Path) -> None:
    problems = isolation.violations(os.environ, directory)
    if sys.platform == "darwin" and not isolation.sandbox_active():
        problems.append("o sandbox do macOS não está ativo (rede IP de saída permitida)")
    if problems:
        raise DriverError("Isolamento incompleto, o app não sobe: " + "; ".join(problems) + ".")


def _size(window) -> None:
    """Zera o mínimo que o app define (a janela original abre maximizada na tela) e fixa o tamanho."""
    window.setMinimumSize(0, 0)
    window.showNormal()
    window.resize(*WINDOW_SIZE)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--session-dir", required=True, type=Path)
    directory = parser.parse_args(argv).session_dir
    try:
        _check_isolation(directory)
    except DriverError as error:
        print(error, file=sys.stderr)
        return 2

    from PyQt6.QtWidgets import QApplication

    from maria_cacau.app import AppCoordinator
    from maria_cacau.app.window import MainWindow
    from maria_cacau.core.bus import bus

    from .locate import dialog_title, modal_dialog

    app = QApplication(sys.argv[:1])
    coordinator = AppCoordinator(app)
    window = next(w for w in app.topLevelWidgets() if isinstance(w, MainWindow))
    tracker = RequestTracker(bus.request_started, bus.request_finished)
    driver = Driver(window, tracker, Settler(tracker, modal_dialog, dialog_title), app.quit)
    server = DriverServer(
        session.server_name(directory),
        driver.handle,
        app.quit,
    )

    def initialized() -> None:
        _size(window)
        driver.ready = True

    bus.app_init_finished.connect(initialized)
    server.start()
    coordinator.launch()
    data_mode.prepare_data()
    status = app.exec()
    server.stop()
    session.remove(directory)
    return status


if __name__ == "__main__":
    sys.exit(main())
