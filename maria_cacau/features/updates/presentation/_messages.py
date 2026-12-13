from typing import Final

from maria_cacau.assets import strings

from ..domain.models import UpdateState

FAILURE_TEXT: Final = {
    UpdateState.DOWNLOAD_FAILED: strings.UPDATES_FAILED_DOWNLOAD,
    UpdateState.VERIFY_FAILED:   strings.UPDATES_FAILED_VERIFY,
    UpdateState.INSTALL_FAILED:  strings.UPDATES_FAILED_INSTALL,
}
