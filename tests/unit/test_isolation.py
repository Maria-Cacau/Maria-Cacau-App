"""Prova do isolamento automático de `tests/unit/conftest.py`.

Cenários:
- rede: tentar conectar ou resolver nome falha na hora;
- storage: o que um teste grava (pasta, cofre, índice e sessão, pelos objetos que os repositórios
  criam no import) não aparece no teste seguinte; a ordem dos testes na classe é a da escrita;
- pasta de dados: é a descartável do ambiente de teste, nunca a real.
"""

import json
import socket
from pathlib import Path

import pytest

from maria_cacau.core.environment import DATA_DIR
from maria_cacau.core.session import session
from maria_cacau.core.storage import StorageKey
from maria_cacau.features.auth.data import repository as auth_repository

KEY = StorageKey.GOOGLE_CREDENTIALS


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
        connections.clear()


class TestUnitIsolationStorage:
    def test_first_test_writes_everywhere(self) -> None:
        """Escreve no cache, no cofre, na pasta e na sessão pelos objetos globais do repositório."""
        # Given
        data = json.dumps({"secret": 1})

        # When
        auth_repository._cache.save("a.json", StorageKey.GOOGLE_CREDENTIALS_FILE)
        auth_repository._security.save(data, KEY)
        auth_repository._security.save("x" * 2000, StorageKey.META_ACCESS_TOKEN)
        session.is_authenticated = True

        # Then
        assert auth_repository._security.retrieve(KEY) == data
        assert auth_repository._security.retrieve(StorageKey.META_ACCESS_TOKEN)
        assert any(DATA_DIR.iterdir())

    def test_second_test_finds_nothing(self) -> None:
        """O teste seguinte começa sem cache, sem credencial, sem índice e com a sessão limpa."""
        # Given / When
        cached = auth_repository._cache.retrieve(StorageKey.GOOGLE_CREDENTIALS_FILE)
        secret = auth_repository._security.retrieve(KEY)
        token = auth_repository._security.retrieve(StorageKey.META_ACCESS_TOKEN)

        # Then
        assert (cached, secret, token) == (None, None, None)
        assert auth_repository._security._index.items() == []
        assert session.is_authenticated is False


class TestUnitIsolationDataDir:
    def test_data_dir_is_the_throwaway_folder(self) -> None:
        """A pasta de dados do teste é temporária, fora da pasta do usuário."""
        # Given
        real = Path.home() / ".mariacacau"

        # When / Then
        assert DATA_DIR.name.startswith("mariacacau-test-")
        assert DATA_DIR != real
