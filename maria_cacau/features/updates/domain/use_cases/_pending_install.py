"""Marca da instalação em andamento: na abertura seguinte separa o instalador que falhou da atualização concluída."""

import contextlib
import json
from enum import Enum

from maria_cacau.core.app_info import APP_INFO
from maria_cacau.core.environment import DATA_DIR

from ...constants import INSTALL_PENDING_NAME
from ..models import ReleaseModel


class InstallOutcome(Enum):
    APPLIED     = 'applied'
    NOT_APPLIED = 'not_applied'


class PendingInstall:
    def __init__(self) -> None:
        self._file = DATA_DIR / INSTALL_PENDING_NAME

    def record(self, release: ReleaseModel) -> None:
        """Best-effort: sem a marca a instalação segue, só não há aviso se ela falhar."""
        marker = {'target': release.version, 'current': APP_INFO.version}
        with contextlib.suppress(OSError):
            self._file.write_text(json.dumps(marker), encoding='utf-8')

    def discard(self) -> None:
        self._file.unlink(missing_ok=True)

    def resolve(self) -> InstallOutcome | None:
        """Lê e apaga a marca; `None` quando não há instalação pendente ou a marca é ilegível."""
        try:
            marker = json.loads(self._file.read_text(encoding='utf-8'))
            previous = str(marker['current'])
        except (OSError, ValueError, KeyError, TypeError):
            self.discard()
            return None
        self.discard()
        if APP_INFO.version == previous:
            return InstallOutcome.NOT_APPLIED
        return InstallOutcome.APPLIED
