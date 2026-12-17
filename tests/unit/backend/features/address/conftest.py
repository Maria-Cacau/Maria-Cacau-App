"""Fixture do ViaCEP: troca a resposta falsa do ambiente de teste por um spy novo a cada teste."""

import pytest

from tests.mocks.viacep import ViaCepGetSpy, install_viacep_spy


@pytest.fixture
def viacep(monkeypatch: pytest.MonkeyPatch) -> ViaCepGetSpy:
    return install_viacep_spy(monkeypatch)
