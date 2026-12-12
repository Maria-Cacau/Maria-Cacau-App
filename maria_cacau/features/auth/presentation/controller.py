"""Controller da feature Auth: conecta signals da view ao ViewModel e atualiza status bar."""

from mc_designsystem.components import DSDialog, DSDialogModel
from mc_designsystem.tokens import DSStatusType
from PyQt6.QtWidgets import QFileDialog

from maria_cacau.assets import strings
from maria_cacau.core.bus import bus
from maria_cacau.core.error import ErrorModel
from maria_cacau.core.observability import observability

from ..domain.events import FeatureEvents as ObsEv
from ..domain.signals import signals
from .view import AuthView
from .viewmodel import AuthViewModel


class AuthController:
    def __init__(self) -> None:
        self.view      = AuthView()
        self.viewmodel = AuthViewModel()
        self._setup_actions()

    def _setup_actions(self) -> None:
        self.view.configure_triggered.connect(self._on_configure)
        self.view.clear_triggered.connect(self._on_clear)

        bus.credentials_configured.connect(self._on_configured)
        bus.credentials_cleared.connect(self._on_cleared)
        signals.error.connect(self._on_error)

    def _on_configure(self) -> None:
        path, _ = QFileDialog.getOpenFileName(
            None, strings.DLG_CERT_TITULO, "", strings.DLG_CERT_FILTRO
        )
        if path:
            self.viewmodel.configure(path)

    def _on_clear(self) -> None:
        model = DSDialogModel(
            strings.DLG_LIMPAR_CERT_TITULO,
            strings.DLG_LIMPAR_CERT_MSG,
            DSStatusType.WARNING,
        )
        if DSDialog.confirm(None, model, strings.DLG_ACAO_LIMPAR, destructive=True):
            self.viewmodel.clear()

    def _on_configured(self) -> None:
        observability.log(ObsEv.CERT_SET)

    def _on_cleared(self) -> None:
        observability.log(ObsEv.CERT_CLEAR)

    def _on_error(self, error: ErrorModel) -> None:
        DSDialog.message(None, error.to_popup())
        observability.log(ObsEv.CERT_ERROR)
