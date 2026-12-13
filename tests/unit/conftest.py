"""Isolamento automático dos testes unitários: sem rede, sem cofre do sistema, pasta de dados
limpa a cada teste e sessão global do app restaurada. Nada aqui abre janela nem usa a sessão
compartilhada dos testes de tela.

Os repositórios criam seus storages no import e o `StorageIndex` guarda o índice em memória; por
isso o estado é zerado onde ele mora (pasta, cofre em memória e índices dos storages globais) em
vez de recriar objetos. Storages criados dentro dos testes leem a pasta já limpa."""

import sys
from collections.abc import Iterator
from pathlib import Path

import pytest

from maria_cacau.core.environment import DATA_DIR
from maria_cacau.core.session import AppSession, session
from maria_cacau.core.storage import SecurityStorage
from maria_cacau.core.storage._index import StorageIndex
from maria_cacau.testing import memory_keyring

_UNIT_DIR = Path(__file__).parent
_TIMEOUT_SECONDS = 5
_KEPT_FILES = {"logs.log"}


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    """Teste unitário que trava reprova em segundos; os testes de tela mantêm o limite do projeto."""
    for item in items:
        if _UNIT_DIR in item.path.parents and item.get_closest_marker("timeout") is None:
            item.add_marker(pytest.mark.timeout(_TIMEOUT_SECONDS))


def _module_indexes() -> list[StorageIndex]:
    """Índices dos `SecurityStorage` que os módulos do app criaram no import."""
    return [
        value._index
        for name, module in list(sys.modules.items())
        if name.startswith("maria_cacau")
        for value in list(vars(module).values())
        if isinstance(value, SecurityStorage)
    ]


def _data_files() -> dict[Path, bytes]:
    return {
        path: path.read_bytes()
        for path in DATA_DIR.rglob("*")
        if path.is_file() and path.name not in _KEPT_FILES
    }


def _replace_data_files(files: dict[Path, bytes]) -> None:
    for path in _data_files():
        path.unlink()
    for path, content in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)


@pytest.fixture(autouse=True)
def isolated_state() -> Iterator[None]:
    """Cada teste começa com pasta de dados, cofre, índices e sessão vazios; o que existia antes
    (por exemplo, o estado semeado pelos testes de tela) volta ao final."""
    files = _data_files()
    keys = dict(memory_keyring._store)
    indexes = [(index, dict(index._data)) for index in _module_indexes()]
    saved_session = dict(vars(session))

    _replace_data_files({})
    memory_keyring._store.clear()
    for index, _ in indexes:
        index._data.clear()
    vars(session).update(vars(AppSession()))
    yield

    _replace_data_files(files)
    memory_keyring._store.clear()
    memory_keyring._store.update(keys)
    for index, data in indexes:
        index._data.clear()
        index._data.update(data)
    vars(session).update(saved_session)
