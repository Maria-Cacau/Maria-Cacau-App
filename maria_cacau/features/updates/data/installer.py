"""Instalador do Windows: como abrir. Quando abrir é decisão do caso de uso."""

import subprocess
import sys
from pathlib import Path

from maria_cacau.core.environment import DATA_DIR

from ..domain.errors import UpdateError

_ARGS = ['/VERYSILENT', '/SUPPRESSMSGBOXES', '/NORESTART', '/CLOSEAPPLICATIONS']


class UpdateInstaller:
    def launch(self, path: Path) -> None:
        if sys.platform != 'win32':
            raise UpdateError('A instalação automática só existe no Windows.')
        command = [str(path), *_ARGS, f'/LOG={DATA_DIR / "update-install.log"}']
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
