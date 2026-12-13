"""Controllers da feature Atualizações: rodapé com pop-ups e seção de Configurações."""

from collections.abc import Callable

from mc_designsystem.components import (DSDialog, DSDialogAction,
                                        DSDialogActionRole, DSDialogModel)
from mc_designsystem.tokens import DSStatusType
from PyQt6.QtCore import QTimer
from PyQt6.QtWidgets import QApplication

from maria_cacau import __app_name__
from maria_cacau.assets import strings
from maria_cacau.core.build import BUILD
from maria_cacau.core.bus import bus
from maria_cacau.core.ids import UpdatesId
from maria_cacau.core.readiness import readiness

from ..domain.models import UpdateState, UpdateStatusModel
from ..domain.signals import signals
from .footer_view import UpdatesFooterView
from .progress_dialogs import UpdatesInstallingDialog, UpdatesWaitingDialog
from .section_view import UpdatesSectionView
from .viewmodel import updates

_QUIT_DELAY_MS = 1500  # o instalador espera até 15 s o app fechar; sobra tempo para ler a mensagem


class UpdatesController:
    def __init__(self) -> None:
        self.footer = UpdatesFooterView()
        self._dialog: DSDialog | None = None
        self._setup_actions()

    def _setup_actions(self) -> None:
        self.footer.download_requested.connect(updates.download)
        self.footer.install_requested.connect(updates.install)
        self.footer.cancel_requested.connect(updates.cancel)

        signals.status_changed.connect(self.handle_status_changed)
        signals.found_on_launch.connect(self.handle_found_on_launch)
        signals.install_started.connect(self.handle_install_started)
        bus.app_init_finished.connect(updates.start)

    ## Respostas

    def handle_status_changed(self, status: UpdateStatusModel) -> None:
        self.footer.show_status(status)
        if status.state is UpdateState.WAITING and not readiness.all_ready():
            self._open_dialog(UpdatesWaitingDialog, on_close=updates.cancel_wait)
        elif status.state is UpdateState.INSTALLING:
            self._open_dialog(UpdatesInstallingDialog)
        else:
            self._close_dialog()

    def handle_found_on_launch(self, status: UpdateStatusModel) -> None:
        current = BUILD.version
        new = status.release.version
        if status.state is UpdateState.READY:
            title, message = strings.UPDATES_DLG_READY_TITLE, strings.UPDATES_DLG_READY_MSG
            confirm_text, identifier, on_confirm = strings.UPDATES_BTN_INSTALL, UpdatesId.DIALOG_READY, updates.install
        else:
            title, message = strings.UPDATES_DLG_AVAILABLE_TITLE, strings.UPDATES_DLG_AVAILABLE_MSG
            confirm_text, identifier, on_confirm = strings.UPDATES_BTN_DOWNLOAD, UpdatesId.DIALOG_AVAILABLE, updates.download
        confirm = DSDialogAction(confirm_text, DSDialogActionRole.PRIMARY, default=True)
        dialog = DSDialog(
            self.footer.window(),
            title=title,
            window_title=__app_name__,
            model=DSDialogModel(title, message.format(new=new, current=current), DSStatusType.INFO),
            actions=[confirm, DSDialogAction(strings.UPDATES_DLG_LATER, DSDialogActionRole.CANCEL)],
            identifier=identifier,
        )
        chosen = dialog.exec()
        dialog.deleteLater()
        if chosen is confirm:
            on_confirm()

    def handle_install_started(self) -> None:
        QTimer.singleShot(_QUIT_DELAY_MS, QApplication.quit)

    ## Interno

    def _open_dialog(self, kind: type[DSDialog], on_close: Callable[[], None] | None = None) -> None:
        if isinstance(self._dialog, kind):
            return
        self._close_dialog()
        self._dialog = kind(self.footer.window())
        if on_close is not None:
            self._dialog.rejected.connect(on_close)
        self._dialog.open()

    def _close_dialog(self) -> None:
        if self._dialog is not None:
            dialog, self._dialog = self._dialog, None
            dialog.close()
            dialog.deleteLater()


class UpdatesSectionController:
    def __init__(self) -> None:
        self.view = UpdatesSectionView(updates.enabled)
        self._state = updates.status.state
        self._setup_actions()
        self._refresh_details()
        self.view.show_status(updates.status)

    def _setup_actions(self) -> None:
        self.view.check_requested.connect(updates.check)
        self.view.download_requested.connect(updates.download)
        self.view.install_requested.connect(updates.install)
        signals.status_changed.connect(self.handle_status_changed)

    def _refresh_details(self) -> None:
        self.view.show_details(BUILD, updates.last_check())

    ## Respostas

    def handle_status_changed(self, status: UpdateStatusModel) -> None:
        if status.state is not self._state:
            self._state = status.state
            self._refresh_details()
        self.view.show_status(status)
