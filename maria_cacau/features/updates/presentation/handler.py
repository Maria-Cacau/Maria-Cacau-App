"""Fachada da feature Atualizações: quem usa só manda verificar, o resto acontece aqui dentro."""

from mc_designsystem.components import (DSDialog, DSDialogAction,
                                        DSDialogActionRole, DSDialogModel,
                                        DSStatusBar)
from mc_designsystem.tokens import DSStatusType
from PyQt6.QtCore import QTimer
from PyQt6.QtWidgets import QApplication

from maria_cacau import __app_name__
from maria_cacau.assets import strings
from maria_cacau.core.build import BUILD
from maria_cacau.core.ids import UpdatesId

from ..domain.models import UpdateState, UpdateStatusModel
from ..domain.signals import signals
from .footer_view import UpdatesFooterView
from .installing_dialog import UpdatesInstallingDialog
from .viewmodel import updates

_QUIT_DELAY_MS = 1500  # o instalador espera até 15 s o app fechar; sobra tempo para ler a mensagem


class UpdatesHandler:
    """Verifica, abre os pop-ups, mostra o andamento na barra de status e fecha o app para instalar."""

    def __init__(self, status_bar: DSStatusBar) -> None:
        self._footer = UpdatesFooterView()
        status_bar.set_accessory(self._footer)
        self._installing: UpdatesInstallingDialog | None = None
        self._setup_actions()

    def _setup_actions(self) -> None:
        self._footer.download_requested.connect(updates.download)
        self._footer.install_requested.connect(updates.install)
        self._footer.cancel_requested.connect(updates.cancel)

        signals.status_changed.connect(self.handle_status_changed)
        signals.found_on_launch.connect(self.handle_found_on_launch)
        signals.install_started.connect(self.handle_install_started)
        QApplication.instance().aboutToQuit.connect(updates.cancel)

    def check(self) -> None:
        """Verificação de abertura: se houver versão nova ou já baixada, o próprio handler avisa."""
        updates.start()

    ## Respostas

    def handle_status_changed(self, status: UpdateStatusModel) -> None:
        self._footer.show_status(status)
        if status.state is UpdateState.INSTALLING:
            self._open_installing()
        else:
            self._close_installing()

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
            self._footer.window(),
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

    def _open_installing(self) -> None:
        if self._installing is None:
            self._installing = UpdatesInstallingDialog(self._footer.window())
            self._installing.open()

    def _close_installing(self) -> None:
        if self._installing is not None:
            self._installing.close()
            self._installing.deleteLater()
            self._installing = None
