"""Ambiente de execução: diretório de dados do app e modo de teste."""

import atexit
import logging
import os
import shutil
import tempfile
from pathlib import Path
from typing import Final


def is_test_mode() -> bool:
    return os.environ.get('MC_TEST_MODE') == '1'


def _discard(path: Path) -> None:
    """Fecha o log antes de apagar: o Windows não remove arquivo aberto."""
    logging.shutdown()
    shutil.rmtree(path, ignore_errors=True)


def _resolve_data_dir() -> Path:
    """No modo de teste o diretório é descartável: nenhuma credencial, cache ou log real é lido
    ou gravado, e o que o teste escreve some com o processo."""
    if not is_test_mode():
        return Path.home() / '.mariacacau'
    path = Path(tempfile.mkdtemp(prefix='mariacacau-test-'))
    atexit.register(_discard, path)
    return path


DATA_DIR: Final[Path] = _resolve_data_dir()
