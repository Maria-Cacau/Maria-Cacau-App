"""Fronteiras do sistema operacional que o teste controla: área de transferência e janelas de
arquivos. Só a resposta da janela é simulada; o código do app que lê ou grava o arquivo roda de verdade."""

from collections.abc import Iterator
from pathlib import Path

import pytest
from PyQt6.QtWidgets import QApplication, QFileDialog


@pytest.fixture
def clipboard() -> Iterator[QApplication]:
    """Devolve a área de transferência ao que havia antes do teste."""
    board = QApplication.clipboard()
    previous = board.text()
    yield board
    board.setText(previous)


class SaveDialog:
    def __init__(self) -> None:
        self.answer = ""

    def choose(self, path: Path) -> None:
        self.answer = str(path)

    def cancel(self) -> None:
        self.answer = ""


@pytest.fixture
def save_dialog(monkeypatch: pytest.MonkeyPatch) -> SaveDialog:
    dialog = SaveDialog()
    monkeypatch.setattr(
        QFileDialog, "getSaveFileName", lambda *args, **kwargs: (dialog.answer, "")
    )
    return dialog


class OpenDialog:
    def __init__(self) -> None:
        self.answer = ""

    def choose(self, path: Path) -> None:
        self.answer = str(path)

    def cancel(self) -> None:
        self.answer = ""


@pytest.fixture
def open_dialog(monkeypatch: pytest.MonkeyPatch) -> OpenDialog:
    dialog = OpenDialog()
    monkeypatch.setattr(
        QFileDialog, "getOpenFileName", lambda *args, **kwargs: (dialog.answer, "")
    )
    return dialog
