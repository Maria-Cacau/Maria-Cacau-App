"""De onde veio o executável em execução."""

import json
from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum
from typing import Final

from maria_cacau import __version__, asset

_STABLE_BRANCH = 'main'
_SHORT_COMMIT = 7


class BuildChannel(StrEnum):
    STABLE = 'stable'
    DEV    = 'dev'


@dataclass(frozen=True)
class BuildInfo:
    """A dev release compila com a mesma versão do pyproject, então só a branch distingue os canais."""

    version: str
    channel: BuildChannel
    branch: str | None
    commit: str | None
    built_at: datetime | None


def _read_build_info() -> BuildInfo:
    """Sem `build.json` (ou ilegível) o app roda do código-fonte: canal DEV, sem origem conhecida."""
    try:
        with open(asset('build.json'), encoding='utf-8') as file:
            raw = json.load(file)
        branch   = str(raw['branch'])
        commit   = str(raw['commit'])[:_SHORT_COMMIT]
        built_at = datetime.fromisoformat(raw['built_at'])
    except (OSError, ValueError, KeyError, TypeError):
        return BuildInfo(__version__, BuildChannel.DEV, None, None, None)
    channel = BuildChannel.STABLE if branch == _STABLE_BRANCH else BuildChannel.DEV
    return BuildInfo(__version__, channel, branch, commit, built_at)


BUILD: Final[BuildInfo] = _read_build_info()
