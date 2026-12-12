"""Base das telas: localiza widgets pelo identificador e age sobre eles como o usuário."""

from typing import TypeVar

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QWidget
from pytestqt.qtbot import QtBot

T = TypeVar("T", bound=QWidget)


class Screen:
    def __init__(self, qtbot: QtBot, window: QWidget) -> None:
        self._qtbot = qtbot
        self._window = window

    def find(self, widget_type: type[T], identifier: str) -> T:
        matches = self._window.findChildren(widget_type, str(identifier))
        assert len(matches) == 1, (
            f"Esperado 1 {widget_type.__name__} com identificador {str(identifier)!r}, "
            f"encontrados {len(matches)}"
        )
        return matches[0]

    def click(self, identifier: str) -> None:
        widget = self.find(QWidget, identifier)
        assert widget.isVisible(), f"{str(identifier)!r} não está visível"
        assert widget.isEnabled(), f"{str(identifier)!r} está desabilitado"
        self._qtbot.mouseClick(widget, Qt.MouseButton.LeftButton)
