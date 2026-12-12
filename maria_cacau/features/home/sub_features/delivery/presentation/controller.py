"""Controller da feature Delivery: conecta signals da view ao ViewModel e trata respostas."""

import time
from datetime import datetime
from pathlib import Path

from PyQt6.QtWidgets import QApplication, QFileDialog

from maria_cacau.assets import strings
from maria_cacau.core.error import ErrorModel, unexpected_error
from maria_cacau.core.observability import observability

from ..domain.events import FeatureEvents as ObsEv
from ..domain.models import DeliverySummaryModel
from ..domain.signals import signals
from .view import DeliveryView
from .viewmodel import DeliveryViewModel

_API_DATE_FORMAT = "%d/%m/%y"


class DeliveryController:
    def __init__(self) -> None:
        self.view = DeliveryView()
        self.viewmodel = DeliveryViewModel()
        self._summary: DeliverySummaryModel | None = None
        self._start_time: float | None = None
        self._setup_actions()

    def _setup_actions(self) -> None:
        self.view.generate_report.connect(self.on_generate_report)
        self.view.clear_report.connect(self.on_clear_report)
        self.view.copy_report.connect(self.on_copy_report)
        self.view.save_report.connect(self.on_save_report)

        signals.report_generated.connect(self.handle_report_generated)
        signals.error.connect(self.handle_error)

    ## Ações de botões

    def on_generate_report(self) -> None:
        self.viewmodel.on_generate(self.view.get_date())
        self.view.prepare_to_fetch()
        self._start_time = time.time()
        observability.log(ObsEv.GENERATE_REPORT_ACTION)

    def on_clear_report(self) -> None:
        self._summary = None
        self.view.clear_content()

    def on_copy_report(self) -> None:
        QApplication.clipboard().setText(self._summary.report)
        observability.log(ObsEv.COPY_REPORT_ACTION)

    def on_save_report(self) -> None:
        path, _ = QFileDialog.getSaveFileName(
            self.view,
            strings.DELIVERIES_SAVE_TITLE,
            self._default_file_name(self._summary),
            strings.DELIVERIES_SAVE_FILTER,
        )
        if not path:
            return
        try:
            Path(path).write_text(self._summary.report, encoding="utf-8")
        except OSError as e:
            self.view.popup.show(unexpected_error(e).to_popup())
            return
        observability.log(ObsEv.SAVE_REPORT_ACTION)

    ## Respostas

    def handle_error(self, error: ErrorModel) -> None:
        self.view.popup.show(error.to_popup())
        self.view.activate_button_state()

    def handle_report_generated(self, data: DeliverySummaryModel) -> None:
        self._summary = data
        self.view.update_data(data)
        duration_s = round(time.time() - self._start_time, 1)
        observability.log(ObsEv.QUERY, date=data.date, duration_s=duration_s)
        self._start_time = None

    ## Privado

    @staticmethod
    def _default_file_name(summary: DeliverySummaryModel) -> str:
        queried = datetime.strptime(summary.date, _API_DATE_FORMAT).date()
        return strings.DELIVERIES_SAVE_FILENAME.format(date=queried.isoformat())
