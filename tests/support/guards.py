"""Guardas que reprovam o teste no teardown: o app captura exceções nos ViewModels e abre diálogos
modais, então rede indevida ou erro mostrado ao usuário passariam despercebidos (ou travariam o teste).

Os patches são de sessão porque a janela abre dentro do primeiro teste que a pede; o registro é
conferido e esvaziado a cada teste."""

import socket
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass

import pytest
from mc_designsystem.components import DSDialog


@pytest.fixture(scope="session")
def guards() -> Iterator[tuple[list[object], list[tuple[str, str]]]]:
    connections: list[object] = []
    dialogs: list[tuple[str, str]] = []
    patch = pytest.MonkeyPatch()

    def refuse_connect(self: socket.socket, address: object) -> None:
        connections.append(address)
        raise OSError(f"Conexão bloqueada no teste: {address!r}")

    def refuse_lookup(host: object, port: object, *args: object, **kwargs: object) -> None:
        connections.append((host, port))
        raise OSError(f"Resolução de nome bloqueada no teste: {host!r}")

    def reject_exec(self: DSDialog) -> None:
        message = self.model.message if self.model else ""
        dialogs.append((self.title, message))

    patch.setattr(socket.socket, "connect", refuse_connect)
    patch.setattr(socket.socket, "connect_ex", refuse_connect)
    patch.setattr(socket, "getaddrinfo", refuse_lookup)
    patch.setattr(DSDialog, "exec", reject_exec)
    yield connections, dialogs
    patch.undo()


@pytest.fixture(autouse=True)
def network_guard(guards: tuple[list[object], list[tuple[str, str]]]) -> Iterator[None]:
    connections, _ = guards
    yield
    attempts = list(connections)
    connections.clear()
    assert not attempts, f"O app tentou abrir conexão de rede: {attempts}"


@pytest.fixture(autouse=True)
def dialog_guard(guards: tuple[list[object], list[tuple[str, str]]]) -> Iterator[None]:
    _, dialogs = guards
    yield
    shown = list(dialogs)
    dialogs.clear()
    assert not shown, f"O app abriu diálogo(s): {shown}"


@dataclass
class ShownDialog:
    title: str = ""
    message: str = ""


@pytest.fixture
def expected_dialog(guards: tuple[list[object], list[tuple[str, str]]]):
    """Declara que o bloco abre exatamente um diálogo; título e mensagem ficam em `ShownDialog`.
    Diálogo fora de um bloco declarado continua reprovando o teste."""
    _, dialogs = guards

    @contextmanager
    def declare() -> Iterator[ShownDialog]:
        before = len(dialogs)
        shown = ShownDialog()
        try:
            yield shown
        except BaseException:
            del dialogs[before:]
            raise
        opened = dialogs[before:]
        assert len(opened) == 1, f"Esperado 1 diálogo, abertos {len(opened)}: {opened}"
        shown.title, shown.message = opened[0]
        del dialogs[before:]

    return declare
