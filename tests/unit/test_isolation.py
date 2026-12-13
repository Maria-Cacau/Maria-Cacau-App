"""Prova do isolamento automático de `tests/support/isolation.py` e `tests/unit/conftest.py`.

Cada teste prova o seu ponto sozinho: a lógica de isolamento roda dentro do teste, sobre o estado
que ele mesmo escreveu antes, então a ordem dos testes não importa.

Cenários:
- rede: conectar e resolver nome falham na hora;
- falhas programadas da planilha e da Meta: descartadas ao entrar;
- storage (global do repositório e aninhado na rota): dentro do isolamento não há cache, credencial,
  índice, sessão nem cliente de rede; ao sair, tudo volta como estava, inclusive o índice.
"""

import socket
from collections.abc import Callable

import pytest

from maria_cacau.core.environment import DATA_DIR
from maria_cacau.core.network import _config as network
from maria_cacau.core.session import session
from maria_cacau.core.storage import (CacheStorage, SecurityStorage,
                                      StorageKey, StorageLocation)
from maria_cacau.features.auth.data import repository as auth_repository
from maria_cacau.testing import (fail_next_meta_post, fail_next_read,
                                 reset_faults, reset_meta_post)
from tests.support.isolation import isolated_state

KEY = StorageKey.GOOGLE_CREDENTIALS


def _module_storage() -> SecurityStorage:
    return auth_repository._security


def _nested_storage() -> SecurityStorage:
    from maria_cacau.backend.features.orders.subfeatures.conversion import route
    return route._service._meta._security


class TestUnitIsolationNetwork:
    def test_connect_fails(self, guards: tuple[list[object], list[tuple[str, str]]]) -> None:
        """Conexão de saída é recusada; o registro da tentativa é consumido para o teste passar."""
        # Given
        connections, _ = guards

        # When / Then
        with pytest.raises(OSError, match="bloqueada"):
            socket.create_connection(("example.com", 80), timeout=1)
        assert connections
        connections.clear()

    def test_name_lookup_fails(self, guards: tuple[list[object], list[tuple[str, str]]]) -> None:
        """A resolução de nome também é recusada."""
        # Given
        connections, _ = guards

        # When / Then
        with pytest.raises(OSError, match="bloqueada"):
            socket.getaddrinfo("example.com", 443)
        assert connections
        connections.clear()


@pytest.mark.parametrize("storage", [_module_storage, _nested_storage], ids=["module", "nested"])
class TestUnitIsolationStorage:
    def test_state_starts_empty(self, storage: Callable[[], SecurityStorage]) -> None:
        """O que foi escrito antes não aparece dentro do isolamento."""
        # Given
        secure = storage()
        secure.save("secret", KEY)
        CacheStorage(DATA_DIR).save({"a": 1}, StorageKey.SHEETS)
        session.is_authenticated = True
        network.override(object())

        # When
        with isolated_state():
            found = (
                secure.retrieve(KEY), CacheStorage(DATA_DIR).retrieve(StorageKey.SHEETS),
                secure._index.items(), session.is_authenticated, network._override_client,
            )

        # Then
        assert found == (None, None, [], False, None)

    def test_state_is_restored_on_exit(self, storage: Callable[[], SecurityStorage]) -> None:
        """Ao sair, voltam o cache, a credencial, o índice, a sessão e o cliente; o escrito dentro some."""
        # Given
        secure = storage()
        client = object()
        secure.save("secret", KEY)
        CacheStorage(DATA_DIR).save({"a": 1}, StorageKey.SHEETS)
        session.is_authenticated = True
        network.override(client)

        # When
        with isolated_state():
            secure.save("other", StorageKey.META_ACCESS_TOKEN)
            CacheStorage(DATA_DIR).save({"b": 2}, StorageKey.META_SETTINGS)
            session.is_authenticated = False

        # Then
        assert secure._index.get(KEY) is StorageLocation.KEYCHAIN
        assert secure.retrieve(KEY) == "secret"
        assert CacheStorage(DATA_DIR).retrieve(StorageKey.SHEETS) == {"a": 1}
        assert session.is_authenticated is True
        assert network._override_client is client
        assert secure.retrieve(StorageKey.META_ACCESS_TOKEN) is None
        assert CacheStorage(DATA_DIR).retrieve(StorageKey.META_SETTINGS) is None


class TestUnitIsolationFaults:
    def test_pending_faults_are_dropped(self) -> None:
        """Falha programada e não consumida por um teste não chega ao seguinte."""
        # Given
        fail_next_read(RuntimeError("planilha"))
        fail_next_meta_post(RuntimeError("meta"))

        # When
        with isolated_state():
            left = (reset_faults(), reset_meta_post())

        # Then
        assert left == (0, 0)
