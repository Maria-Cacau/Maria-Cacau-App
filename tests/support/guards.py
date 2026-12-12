"""Guardas que reprovam o teste no teardown: o app captura exceções nos ViewModels e abre diálogos
modais, então rede indevida ou erro mostrado ao usuário passariam despercebidos (ou travariam o teste).

Os patches são de sessão porque a janela abre dentro do primeiro teste que a pede; o registro é
conferido e esvaziado a cada teste."""

import socket
from collections.abc import Iterator

import pytest
from mc_designsystem.components import DSDialog


@pytest.fixture(scope="session")
def guards() -> Iterator[tuple[list[object], list[str]]]:
    connections: list[object] = []
    dialogs: list[str] = []
    patch = pytest.MonkeyPatch()

    def refuse_connect(self: socket.socket, address: object) -> None:
        connections.append(address)
        raise OSError(f"Conexão bloqueada no teste: {address!r}")

    def refuse_lookup(host: object, port: object, *args: object, **kwargs: object) -> None:
        connections.append((host, port))
        raise OSError(f"Resolução de nome bloqueada no teste: {host!r}")

    def reject_exec(self: DSDialog) -> None:
        message = self.model.message if self.model else ""
        dialogs.append(f"{self.title}: {message}")

    patch.setattr(socket.socket, "connect", refuse_connect)
    patch.setattr(socket.socket, "connect_ex", refuse_connect)
    patch.setattr(socket, "getaddrinfo", refuse_lookup)
    patch.setattr(DSDialog, "exec", reject_exec)
    yield connections, dialogs
    patch.undo()


@pytest.fixture(autouse=True)
def network_guard(guards: tuple[list[object], list[str]]) -> Iterator[None]:
    connections, _ = guards
    yield
    attempts = list(connections)
    connections.clear()
    assert not attempts, f"O app tentou abrir conexão de rede: {attempts}"


@pytest.fixture(autouse=True)
def dialog_guard(guards: tuple[list[object], list[str]]) -> Iterator[None]:
    _, dialogs = guards
    yield
    shown = list(dialogs)
    dialogs.clear()
    assert not shown, f"O app abriu diálogo(s): {shown}"
