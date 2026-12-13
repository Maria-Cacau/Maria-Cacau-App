"""Configuração global dos testes: liga o ambiente de teste antes de qualquer import do app e expõe as
fixtures de `tests/support`."""

import os
import sys

import pytest

if "maria_cacau.core.environment" in sys.modules and os.environ.get("MC_ENVIRONMENT") != "test":
    raise pytest.UsageError(
        "maria_cacau.core.environment foi carregado fora do ambiente de teste: "
        "o diretório de dados seria o real."
    )

os.environ["MC_ENVIRONMENT"] = "test"

from tests.support.app import main_window  # noqa: F401
from tests.support.guards import (dialog_guard, guards,  # noqa: F401
                                  network_guard)
from tests.support.screens.products import products  # noqa: F401
