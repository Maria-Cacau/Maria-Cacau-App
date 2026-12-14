"""A planilha falsa que a regressão do app instalado serve em `tests/regression/netmock/sheet.json` é a do ambiente de teste.

Cenário:
- a planilha guardada, com as datas de 1º pagamento dos pedidos da Meta deslocadas para hoje, é igual à de `maria_cacau.testing.data`.
"""

import importlib.util
from pathlib import Path

from maria_cacau.testing.data import HEADER, ROWS

_SESSION = Path(__file__).parents[2] / "regression" / "netmock" / "session.py"


def test_the_committed_sheet_is_the_one_of_the_test_environment():
    spec = importlib.util.spec_from_file_location("netmock_session", _SESSION)
    session = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(session)

    assert session.shifted_sheet() == [HEADER, *ROWS]
