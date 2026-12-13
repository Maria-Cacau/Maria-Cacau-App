"""Log do app (`observability.log`): formato da linha e destino.

Cenários:
- evento sem dados: só o nome; com dados: texto entre aspas, número e booleano sem;
- ordem dos dados preservada;
- criar outra instância não duplica o destino do log (cada evento sai uma vez).

Fora deste arquivo: quais eventos cada módulo emite (`test_client.py`, `test_server.py`).
"""

import logging
from enum import Enum

import pytest

from maria_cacau.core.observability import AppEvent, _Observability, observability


class Event(Enum):
    SAMPLE = "SAMPLE"


class TestObservabilityFormat:
    def test_event_without_data_is_only_its_name(self, caplog: pytest.LogCaptureFixture) -> None:
        """Sem dados, a linha é só o nome do evento."""
        # Given / When
        with caplog.at_level(logging.INFO, logger="maria_cacau"):
            observability.log(AppEvent.APP_START)

        # Then
        assert caplog.messages == ["APP_START"]

    def test_strings_are_quoted_and_other_values_are_not(self, caplog: pytest.LogCaptureFixture) -> None:
        """Texto vai entre aspas; número e booleano, crus; a ordem dos dados é mantida."""
        # Given / When
        with caplog.at_level(logging.INFO, logger="maria_cacau"):
            observability.log(Event.SAMPLE, where="x y", count=3, ratio=0.5, ok=True)

        # Then
        assert caplog.messages == ['SAMPLE  where="x y"  count=3  ratio=0.5  ok=True']

    def test_new_instance_does_not_duplicate_handlers(self) -> None:
        """Instanciar de novo reaproveita o destino já ligado ao logger."""
        # Given
        before = list(logging.getLogger("maria_cacau").handlers)

        # When
        _Observability()

        # Then
        assert logging.getLogger("maria_cacau").handlers == before
