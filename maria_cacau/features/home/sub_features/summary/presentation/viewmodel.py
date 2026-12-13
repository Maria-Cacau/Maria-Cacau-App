"""ViewModel da feature Summary: executa o UseCase em background e emite resultados via signals."""

from concurrent.futures import ThreadPoolExecutor

from maria_cacau.core.error import ErrorModel, unexpected_error

from ..domain.signals import signals
from ..domain.use_case import SummaryUseCase


class SummaryViewModel:
    def __init__(self) -> None:
        self.use_case = SummaryUseCase()
        self.executor = ThreadPoolExecutor(max_workers=1)

    def on_generate(self, start: str, end: str) -> None:
        self.executor.submit(lambda: self._fetch(start, end))

    def _fetch(self, start: str, end: str) -> None:
        try:
            summary = self.use_case.get_summary(start, end)
            signals.report_generated.emit(summary)
        except ErrorModel as e:
            signals.error.emit(e)
        except Exception as e:
            signals.error.emit(unexpected_error(e))
