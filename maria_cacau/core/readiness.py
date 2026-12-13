"""Quem pode estar no meio de um trabalho que o fechamento do app interromperia.

Cada feature se cadastra e responde por si. Quem precisa fechar o app pergunta ao registro, sem
conhecer as features."""

from typing import Final, Protocol
from weakref import WeakSet


class ReadinessCheck(Protocol):
    def is_ready(self) -> bool:
        """Verdadeiro quando nada da feature se perde se o app fechar agora."""
        ...


class _Readiness:
    def __init__(self) -> None:
        self._checks: WeakSet[ReadinessCheck] = WeakSet()

    def register(self, check: ReadinessCheck) -> None:
        """Não mantém a feature viva: quando ela é descartada, sai do registro sozinha."""
        self._checks.add(check)

    def all_ready(self) -> bool:
        return all(check.is_ready() for check in list(self._checks))


readiness: Final = _Readiness()
