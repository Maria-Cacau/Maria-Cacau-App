"""ViewModel da feature Delivery: executa o UseCase em background e emite resultados via signals."""

from maria_cacau.core.error import ErrorModel, unexpected_error
from maria_cacau.core.executor import FeatureExecutor
from maria_cacau.core.readiness import readiness

from ..domain.signals import signals
from ..domain.use_case import DeliveryUseCase


class DeliveryViewModel:
    def __init__(self) -> None:
        self.use_case = DeliveryUseCase()
        self.executor = FeatureExecutor()
        readiness.register(self)

    def is_ready(self) -> bool:
        return self.executor.is_idle

    def on_generate(self, date: str) -> None:
        self.executor.submit(lambda: self._fetch(date))

    def _fetch(self, date: str) -> None:
        try:
            summary = self.use_case.get_summary(date)
            signals.report_generated.emit(summary)
        except ErrorModel as e:
            signals.error.emit(e)
        except Exception as e:
            signals.error.emit(unexpected_error(e))
