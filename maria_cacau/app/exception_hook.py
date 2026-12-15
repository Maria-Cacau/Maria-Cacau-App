"""Exceção não tratada: registra no log e avisa o usuário em vez de deixar o PyQt encerrar o app."""

import contextlib
import os
import sys
import traceback
from types import TracebackType

from mc_designsystem.components import DSDialog
from PyQt6.QtWidgets import QApplication

from maria_cacau.core.error import unexpected_error
from maria_cacau.core.observability import AppEvent, observability


def handle_uncaught(
    exc_type: type[BaseException], exc: BaseException, tb: TracebackType | None,
) -> None:
    """A mensagem da exceção fica fora do log: pode carregar dado do cliente. Entram o tipo e o local."""
    if not issubclass(exc_type, Exception):
        sys.__excepthook__(exc_type, exc, tb)
        return
    with contextlib.suppress(Exception):  # o próprio aviso nunca pode derrubar o app
        frame = traceback.extract_tb(tb)[-1] if tb else None
        where = f'{os.path.basename(frame.filename)}:{frame.lineno}:{frame.name}' if frame else None
        observability.log(AppEvent.ERROR, code='E001', error=exc_type.__name__, where=where)
        DSDialog.message(QApplication.activeWindow(), unexpected_error(exc).to_popup())


def install() -> None:
    sys.excepthook = handle_uncaught
