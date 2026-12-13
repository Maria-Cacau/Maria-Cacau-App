"""Controller da seção Atualizações, exibida em Configurações."""

from maria_cacau.core.build import BUILD

from ..domain.models import UpdateStatusModel
from ..domain.signals import signals
from .section_view import UpdatesSectionView
from .viewmodel import updates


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
