import re
from dataclasses import dataclass
from enum import Enum

FOOTER_FAILURE_LIMIT = 2  # a partir daqui o rodapé não insiste: tentar de novo fica só em Configurações

_VERSION_RE = re.compile(r'\d+(\.\d+)*')


def parse_version(text: str) -> tuple[int, ...]:
    """Aceita só `N(.N)*`: sufixos como `-beta` ou prefixo `v` não têm ordem definida aqui."""
    if not _VERSION_RE.fullmatch(text):
        raise ValueError(f'Versão inválida: {text!r}')
    return tuple(int(part) for part in text.split('.'))


@dataclass(frozen=True)
class ReleaseModel:
    version: str
    url: str
    sha256: str
    size: int

    def is_newer_than(self, version: str) -> bool:
        return parse_version(self.version) > parse_version(version)


class UpdateState(Enum):
    IDLE            = 'idle'
    CHECKING        = 'checking'
    UP_TO_DATE      = 'up_to_date'
    AVAILABLE       = 'available'
    DOWNLOADING     = 'downloading'
    READY           = 'ready'
    WAITING         = 'waiting'
    INSTALLING      = 'installing'
    DOWNLOAD_FAILED = 'download_failed'
    VERIFY_FAILED   = 'verify_failed'
    INSTALL_FAILED  = 'install_failed'


FAILED_STATES = frozenset({
    UpdateState.DOWNLOAD_FAILED,
    UpdateState.VERIFY_FAILED,
    UpdateState.INSTALL_FAILED,
})


@dataclass(frozen=True)
class UpdateStatusModel:
    state: UpdateState = UpdateState.IDLE
    release: ReleaseModel | None = None
    received: int = 0
    failures: int = 0

    @property
    def percent(self) -> int:
        if self.release is None or self.release.size <= 0:
            return 0
        return max(0, min(100, self.received * 100 // self.release.size))

    @property
    def failed(self) -> bool:
        return self.state in FAILED_STATES

    @property
    def footer_visible(self) -> bool:
        if self.failed or self.state is UpdateState.AVAILABLE:
            return self.failures < FOOTER_FAILURE_LIMIT
        return self.state in (UpdateState.DOWNLOADING, UpdateState.READY)
