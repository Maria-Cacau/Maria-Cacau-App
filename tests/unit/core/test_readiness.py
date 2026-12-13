"""`core/readiness.py`: o registro que diz se o app pode fechar sem perder trabalho.

Cenários:
- registro vazio está pronto;
- todos prontos é pronto; um ocupado basta para não estar, em qualquer posição;
- volta a ficar pronto quando o ocupado termina (a resposta é lida na hora, não guardada);
- feature descartada sai do registro sozinha e deixa de segurar o fechamento;
- registrar a mesma feature duas vezes não muda a resposta.

Fora deste arquivo: o que cada feature considera estar ocupada (testes dos viewmodels).
"""

import gc

import pytest

from maria_cacau.core.readiness import _Readiness
from tests.mocks.updates import BusyCheck


class TestReadiness:
    def test_empty_registry_is_ready(self) -> None:
        """Ninguém cadastrado, nada a esperar."""
        # When
        ready = _Readiness().all_ready()

        # Then
        assert ready is True

    @pytest.mark.parametrize('states', [[True], [True, True, True]])
    def test_all_ready_is_ready(self, states: list[bool]) -> None:
        """Todos prontos, o app pode fechar."""
        # Given
        registry = _Readiness()
        checks = [BusyCheck(state) for state in states]
        for check in checks:
            registry.register(check)

        # When
        ready = registry.all_ready()

        # Then
        assert ready is True

    @pytest.mark.parametrize('states', [[False], [False, True, True], [True, False, True], [True, True, False]])
    def test_one_busy_is_enough_to_not_be_ready(self, states: list[bool]) -> None:
        """Um só ocupado, em qualquer posição, segura o fechamento."""
        # Given
        registry = _Readiness()
        checks = [BusyCheck(state) for state in states]
        for check in checks:
            registry.register(check)

        # When
        ready = registry.all_ready()

        # Then
        assert ready is False

    def test_answer_follows_the_feature(self) -> None:
        """A resposta é lida a cada pergunta: terminou o trabalho, volta a estar pronto."""
        # Given
        registry = _Readiness()
        check = BusyCheck(False)
        registry.register(check)
        before = registry.all_ready()

        # When
        check.ready = True

        # Then
        assert (before, registry.all_ready()) == (False, True)

    def test_discarded_feature_leaves_the_registry(self) -> None:
        """Feature descartada (mesmo ocupada) não segura o fechamento."""
        # Given
        registry = _Readiness()
        busy = BusyCheck(False)
        registry.register(busy)
        before = registry.all_ready()

        # When
        del busy
        gc.collect()

        # Then
        assert (before, registry.all_ready()) == (False, True)

    def test_registering_twice_counts_once(self) -> None:
        """A mesma feature duas vezes responde como uma."""
        # Given
        registry = _Readiness()
        check = BusyCheck(True)
        registry.register(check)
        registry.register(check)

        # When
        check.ready = False

        # Then
        assert registry.all_ready() is False
