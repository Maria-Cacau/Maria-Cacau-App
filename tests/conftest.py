"""Configuração global dos testes: liga o ambiente de teste e a plataforma Qt offscreen (sem abrir
janelas na tela; `QT_QPA_PLATFORM` definido antes sobrepõe) antes de qualquer import do app, e expõe
as fixtures de `tests/support`."""

import os
import sys

import pytest

if "maria_cacau.core.environment" in sys.modules and os.environ.get("MC_ENVIRONMENT") != "test":
    raise pytest.UsageError(
        "maria_cacau.core.environment foi carregado fora do ambiente de teste: "
        "o diretório de dados seria o real."
    )

os.environ["MC_ENVIRONMENT"] = "test"
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from tests.support.app import main_window  # noqa: F401
from tests.support.faults import sheet_fault  # noqa: F401
from tests.support.guards import (dialog_guard, expected_dialog,  # noqa: F401
                                  guards, network_guard)
from tests.support.screens.deliveries import deliveries  # noqa: F401
from tests.support.screens.products import products  # noqa: F401
from tests.support.screens.settings import settings  # noqa: F401
from tests.support.system import (clipboard, open_dialog,  # noqa: F401
                                  save_dialog)


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    """Todo teste de `tests/automation` cobre um cenário e cada cenário tem um teste só."""
    seen: dict[str, str] = {}
    for item in items:
        if "tests/automation/" not in item.nodeid:
            continue
        marker = item.get_closest_marker("scenario")
        if marker is None or len(marker.args) != 1:
            raise pytest.UsageError(f"{item.nodeid}: falta @pytest.mark.scenario(\"<id>\")")
        scenario = marker.args[0]
        if scenario in seen:
            raise pytest.UsageError(
                f"Cenário {scenario} repetido em {seen[scenario]} e {item.nodeid}"
            )
        seen[scenario] = item.nodeid
