"""Dublês do modo de teste (`MC_TEST_MODE=1`). Só é importado de dentro dos ramos
`is_test_mode()`; fora do modo de teste este pacote nunca é carregado."""

from ._keyring import memory_keyring
from ._meta import fake_meta_post
from ._sheets import create_sheets_client
from ._storage import seed_storage

__all__ = [
    'create_sheets_client',
    'fake_meta_post',
    'memory_keyring',
    'seed_storage',
]
