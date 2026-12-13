"""Diálogo sem ações exibido enquanto o instalador assume o lugar do app."""

from mc_designsystem.components import DSDialog, DSDialogModel, DSProgressBar
from PyQt6.QtWidgets import QWidget

from maria_cacau import __app_name__
from maria_cacau.assets import strings
from maria_cacau.core.ids import UpdatesId


class UpdatesInstallingDialog(DSDialog):
    def __init__(self, parent: QWidget | None) -> None:
        super().__init__(
            parent,
            title=strings.UPDATES_DLG_INSTALLING_TITLE,
            window_title=__app_name__,
            model=DSDialogModel(
                strings.UPDATES_DLG_INSTALLING_TITLE,
                strings.UPDATES_DLG_INSTALLING_MSG,
                status=None,
            ),
            content=DSProgressBar(0, loading=True),
            identifier=UpdatesId.DIALOG_INSTALLING,
        )
