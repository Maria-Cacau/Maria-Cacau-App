"""Estado global do app zerado e devolvido: pasta de dados, cofre, índices dos storages, sessão,
cliente de rede e dublês de `maria_cacau.testing`.

Não cobre `os.environ`: quem altera variável de ambiente usa `monkeypatch`."""

import gc
import weakref
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

from maria_cacau.core.environment import DATA_DIR
from maria_cacau.core.network import _config as network
from maria_cacau.core.session import AppSession, session
from maria_cacau.core.storage._index import StorageIndex
from maria_cacau.testing import memory_keyring, reset_faults, reset_meta_post

_KEPT_FILES = {"logs.log"}

_indexes: "weakref.WeakSet[StorageIndex]" = weakref.WeakSet(
    obj for obj in gc.get_objects() if isinstance(obj, StorageIndex)
)
_original_init = StorageIndex.__init__


def _tracked_init(self: StorageIndex, *args: object, **kwargs: object) -> None:
    _original_init(self, *args, **kwargs)
    _indexes.add(self)


StorageIndex.__init__ = _tracked_init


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


@contextmanager
def isolated_state() -> Iterator[None]:
    """Dentro do bloco tudo começa vazio; ao sair, o que existia antes volta."""
    files = _data_files()
    keys = dict(memory_keyring._store)
    indexes = [(index, dict(index._data)) for index in list(_indexes)]
    saved_session = dict(vars(session))
    saved_client = network._override_client

    _replace_data_files({})
    memory_keyring._store.clear()
    for index, _ in indexes:
        index._data.clear()
    vars(session).update(vars(AppSession()))
    network._override_client = None
    reset_faults()
    reset_meta_post()
    try:
        yield
    finally:
        reset_faults()
        reset_meta_post()
        network._override_client = saved_client
        _replace_data_files(files)
        memory_keyring._store.clear()
        memory_keyring._store.update(keys)
        for index, data in indexes:
            index._data.clear()
            index._data.update(data)
        vars(session).update(saved_session)
