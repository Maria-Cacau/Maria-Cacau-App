"""Instalação da atualização já baixada."""

import subprocess
import sys
from pathlib import Path

from maria_cacau.core.environment import DATA_DIR

from ...data import UpdatesRepository
from ..errors import UpdateError
from ..models import ReleaseModel

_INSTALLER_ARGS = ['/VERYSILENT', '/SUPPRESSMSGBOXES', '/NORESTART', '/CLOSEAPPLICATIONS']


class InstallUpdateUseCase:
    def __init__(self) -> None:
        self.repository = UpdatesRepository()

    def execute(self, release: ReleaseModel) -> None:
        """Confere, extrai e abre o instalador; quem chamou fecha o app, que o instalador espera."""
        self._launch(self.repository.prepare_installer(release))

    def _launch(self, path: Path) -> None:
        if sys.platform != 'win32':
            raise UpdateError('A instalação automática só existe no Windows.')
        command = [str(path), *_INSTALLER_ARGS, f'/LOG={DATA_DIR / "update-install.log"}']
        flags   = subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP
        try:
            # O instalador precisa sobreviver ao app, que fecha logo em seguida; se o app roda
            # dentro de um job que proíbe o breakaway, o Popen falha e tenta sem ele.
            subprocess.Popen(command, creationflags=flags | subprocess.CREATE_BREAKAWAY_FROM_JOB,
                             close_fds=True)
        except OSError:
            try:
                subprocess.Popen(command, creationflags=flags, close_fds=True)
            except OSError as error:
                raise UpdateError('Não foi possível iniciar o instalador.') from error
