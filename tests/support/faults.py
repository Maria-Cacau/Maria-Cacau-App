"""Falhas da planilha de teste: desligadas por padrão e zeradas ao fim de cada teste."""

from collections.abc import Callable, Iterator

import pytest

from maria_cacau.testing import fail_next_read, reset_faults


@pytest.fixture
def sheet_fault() -> Iterator[Callable[[Exception], None]]:
    yield fail_next_read
    unconsumed = reset_faults()
    assert unconsumed == 0, f"{unconsumed} falha(s) da planilha não foram consumidas"
