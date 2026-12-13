"""`core/executor.py`: executor de uma tarefa por vez que sabe se ainda há trabalho.

Cenários:
- sem tarefa está livre;
- ocupado com uma tarefa rodando e com tarefa só na fila;
- livre quando a última termina, inclusive quando ela levanta exceção;
- as tarefas rodam uma por vez e na ordem enviada, e o resultado do `submit` chega;
- `submit` recusado depois do `shutdown` não deixa o executor ocupado.

Fora deste arquivo: o que cada feature faz dentro da tarefa.
"""

import threading
from collections.abc import Iterator

import pytest

from maria_cacau.core.executor import FeatureExecutor


@pytest.fixture
def executor() -> Iterator[FeatureExecutor]:
    pool = FeatureExecutor()
    yield pool
    pool.shutdown(wait=True)


class _Gate:
    """Tarefa que só termina quando o teste libera; avisa quando começou a rodar."""

    def __init__(self) -> None:
        self.started = threading.Event()
        self.release = threading.Event()

    def __call__(self) -> str:
        self.started.set()
        self.release.wait(timeout=3)
        return 'done'


class TestFeatureExecutor:
    def test_without_tasks_is_idle(self, executor: FeatureExecutor) -> None:
        """Recém-criado, está livre."""
        # When
        idle = executor.is_idle

        # Then
        assert idle is True

    def test_running_task_makes_it_busy(self, executor: FeatureExecutor) -> None:
        """Enquanto a tarefa roda, está ocupado; ao terminar, livre."""
        # Given
        gate = _Gate()
        executor.submit(gate)
        gate.started.wait(timeout=3)

        # When
        busy = executor.is_idle
        gate.release.set()
        executor.shutdown(wait=True)

        # Then
        assert (busy, executor.is_idle) == (False, True)

    def test_queued_task_keeps_it_busy_after_the_first_finishes(self, executor: FeatureExecutor) -> None:
        """Com uma tarefa na fila atrás da que roda, só fica livre depois da segunda."""
        # Given
        first, second = _Gate(), _Gate()
        executor.submit(first)
        executor.submit(second)
        first.started.wait(timeout=3)

        # When
        queued = executor.is_idle
        first.release.set()
        second.started.wait(timeout=3)
        after_first = executor.is_idle
        second.release.set()
        executor.shutdown(wait=True)

        # Then
        assert (queued, after_first, executor.is_idle) == (False, False, True)

    def test_second_task_waits_for_the_first(self, executor: FeatureExecutor) -> None:
        """Com a primeira presa, a segunda nem começa: duas consultas da mesma tela não se cruzam."""
        # Given
        first, second = _Gate(), _Gate()
        executor.submit(first)
        executor.submit(second)
        first.started.wait(timeout=3)

        # When
        overlapped = second.started.wait(timeout=0.1)
        first.release.set()
        ran_after = second.started.wait(timeout=3)
        second.release.set()

        # Then
        assert (overlapped, ran_after) == (False, True)

    def test_exception_in_the_task_frees_it(self, executor: FeatureExecutor) -> None:
        """Tarefa que levanta exceção também libera o executor."""
        # Given
        def explode() -> None:
            raise ValueError('falhou')

        future = executor.submit(explode)

        # When
        executor.shutdown(wait=True)

        # Then
        assert executor.is_idle is True
        assert isinstance(future.exception(), ValueError)

    def test_runs_in_order_with_arguments_and_returns_the_result(self, executor: FeatureExecutor) -> None:
        """Uma por vez, na ordem enviada, com argumentos, e o `Future` devolve o resultado."""
        # Given
        seen: list[int] = []

        def work(number: int, *, factor: int) -> int:
            seen.append(number)
            return number * factor

        # When
        futures = [executor.submit(work, n, factor=10) for n in (1, 2, 3)]
        results = [future.result(timeout=3) for future in futures]

        # Then
        assert (seen, results) == ([1, 2, 3], [10, 20, 30])

    def test_submit_after_shutdown_is_refused_and_leaves_it_idle(self) -> None:
        """Recusado, não conta como pendente: o app não fica esperando uma tarefa que não existe."""
        # Given
        pool = FeatureExecutor()
        pool.shutdown(wait=True)

        # When / Then
        with pytest.raises(RuntimeError):
            pool.submit(lambda: None)
        assert pool.is_idle is True
