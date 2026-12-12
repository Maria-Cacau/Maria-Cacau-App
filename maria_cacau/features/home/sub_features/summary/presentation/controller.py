"""Controller da feature Summary: conecta signals da view ao ViewModel e trata respostas."""

import time
from pathlib import Path

from PyQt6.QtWidgets import QApplication, QFileDialog

from maria_cacau.assets import strings
from maria_cacau.core.error import ErrorModel, unexpected_error
from maria_cacau.core.observability import observability

from ..domain.events import FeatureEvents as ObsEv
from ..domain.models import ProductsSummaryModel
from ..domain.signals import signals
from .view import SummaryView
from .viewmodel import SummaryViewModel


class SummaryController:
    def __init__(self) -> None:
        self.view = SummaryView()
        self.viewmodel = SummaryViewModel()
        self._summary: ProductsSummaryModel | None = None
        self._start_time: float | None = None
        self._last_start = ""
        self._last_end = ""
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
        self._last_start, self._last_end = self.view.get_date_range()
        self.viewmodel.on_generate(self._last_start, self._last_end)
        self.view.prepare_to_fetch()
        self._start_time = time.time()
        observability.log(ObsEv.GENERATE_REPORT_ACTION)

    def on_clear_report(self) -> None:
        self._summary = None
        self.view.clear_content()

    def on_copy_report(self) -> None:
        if self._summary is None:
            return
        QApplication.clipboard().setText(self._summary.report)
        observability.log(ObsEv.COPY_REPORT_ACTION)

    def on_save_report(self) -> None:
        if self._summary is None:
            return
        path, _ = QFileDialog.getSaveFileName(
            self.view,
            strings.PRODUCTS_SAVE_TITLE,
            self._default_file_name(self._summary),
            strings.PRODUCTS_SAVE_FILTER,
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

    def handle_report_generated(self, data: ProductsSummaryModel) -> None:
        self._summary = data
        self.view.update_data(data)
        duration_s = round(time.time() - self._start_time, 1)
        observability.log(ObsEv.QUERY, start=self._last_start, end=self._last_end, duration_s=duration_s)
        self._start_time = None

    ## Privado

    @staticmethod
    def _default_file_name(summary: ProductsSummaryModel) -> str:
        return strings.PRODUCTS_SAVE_FILENAME.format(
            start=summary.start.replace("/", "-"),
            end=summary.end.replace("/", "-"),
        )
