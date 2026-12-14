"""Remove a pasta `updates` da pasta de dados ao fim de cada teste: o isolamento apaga os arquivos,
mas a pasta vazia sobraria e apareceria na listagem dos testes de outras áreas."""

import shutil
from collections.abc import Iterator

import pytest

from maria_cacau.core.environment import DATA_DIR


@pytest.fixture(autouse=True)
def _no_updates_dir_left() -> Iterator[None]:
    yield
    shutil.rmtree(DATA_DIR / 'updates', ignore_errors=True)
