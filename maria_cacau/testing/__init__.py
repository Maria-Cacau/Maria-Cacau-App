"""Dublês do ambiente de teste (`MC_ENVIRONMENT=test`). Só é importado de dentro dos ramos
`AppEnvironment.TEST`; em produção este pacote nunca é carregado."""

from ._faults import fail_next_read, reset_faults
from ._keyring import memory_keyring
from ._meta import fake_meta_post
from ._sheets import create_sheets_client
from ._storage import seed_storage

__all__ = [
    'create_sheets_client',
    'fail_next_read',
    'fake_meta_post',
    'memory_keyring',
    'reset_faults',
    'seed_storage',
]
