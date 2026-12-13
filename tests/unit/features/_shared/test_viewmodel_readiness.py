"""Viewmodels que fazem trabalho em background: cadastro no registro de prontidão e `is_ready`.

Cenários (summary, delivery, meta_conversion, auth, sheets):
- ao serem criados entram no registro;
- `is_ready` fica falso enquanto uma tarefa roda e verdadeiro quando termina.

Fora deste arquivo: o que cada viewmodel executa (testes de cada feature).
"""

import importlib
import threading
from collections.abc import Iterator

import pytest

from maria_cacau.core.readiness import _Readiness

_VIEWMODELS = [
    ('maria_cacau.features.home.sub_features.summary.presentation.viewmodel', 'SummaryViewModel'),
    ('maria_cacau.features.home.sub_features.delivery.presentation.viewmodel', 'DeliveryViewModel'),
    ('maria_cacau.features.home.sub_features.meta_conversion.presentation.viewmodel', 'MetaConversionViewModel'),
    ('maria_cacau.features.auth.presentation.viewmodel', 'AuthViewModel'),
    ('maria_cacau.features.sheets.presentation.viewmodel', 'SheetsViewModel'),
]


@pytest.fixture(params=_VIEWMODELS, ids=[name for _, name in _VIEWMODELS])
def built(request: pytest.FixtureRequest, monkeypatch: pytest.MonkeyPatch) -> Iterator[tuple[object, _Readiness]]:
    module_name, class_name = request.param
    module = importlib.import_module(module_name)
    registry = _Readiness()
    monkeypatch.setattr(module, 'readiness', registry)
    viewmodel = getattr(module, class_name)()
    yield viewmodel, registry
    viewmodel.executor.shutdown(wait=True)


class TestViewModelReadiness:
    def test_is_ready_follows_the_running_task(self, built: tuple[object, _Readiness]) -> None:
        """Livre sem tarefa, ocupado enquanto ela roda, livre de novo ao terminar."""
        # Given
        viewmodel, _ = built
        started, release = threading.Event(), threading.Event()

        def task() -> None:
            started.set()
            release.wait(timeout=3)

        before = viewmodel.is_ready()
        viewmodel.executor.submit(task)
        started.wait(timeout=3)

        # When
        during = viewmodel.is_ready()
        release.set()
        viewmodel.executor.shutdown(wait=True)

        # Then
        assert (before, during, viewmodel.is_ready()) == (True, False, True)

    def test_registers_itself(self, built: tuple[object, _Readiness]) -> None:
        """O registro enxerga a tarefa do viewmodel: ele se cadastrou."""
        # Given
        viewmodel, registry = built
        started, release = threading.Event(), threading.Event()

        def task() -> None:
            started.set()
            release.wait(timeout=3)

        viewmodel.executor.submit(task)
        started.wait(timeout=3)

        # When
        during = registry.all_ready()
        release.set()
        viewmodel.executor.shutdown(wait=True)

        # Then
        assert (during, registry.all_ready()) == (False, True)
