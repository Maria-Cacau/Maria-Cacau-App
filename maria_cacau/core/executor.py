"""Execução em background das features."""

import threading
from concurrent.futures import Future, ThreadPoolExecutor


class FeatureExecutor(ThreadPoolExecutor):
    """Executa uma tarefa por vez e sabe dizer se ainda há alguma na fila ou rodando."""

    def __init__(self) -> None:
        super().__init__(max_workers=1)
        self._pending = 0
        self._pending_lock = threading.Lock()

    @property
    def is_idle(self) -> bool:
        with self._pending_lock:
            return self._pending == 0

    def submit(self, fn, /, *args, **kwargs) -> Future:
        with self._pending_lock:
            self._pending += 1
        try:
            future = super().submit(fn, *args, **kwargs)
        except BaseException:
            self._finish()
            raise
        future.add_done_callback(self._finish)
        return future

    def _finish(self, _: Future | None = None) -> None:
        with self._pending_lock:
            self._pending -= 1
