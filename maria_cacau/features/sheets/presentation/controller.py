from mc_designsystem.components import (DSDialog, DSDialogAction,
                                        DSDialogActionRole, DSDialogModel,
                                        DSTextInput)
from mc_designsystem.tokens import DSStatusType
from PyQt6.QtWidgets import QDialog

from maria_cacau.assets import strings
from maria_cacau.core import session
from maria_cacau.core.bus import bus
from maria_cacau.core.error import ErrorModel
from maria_cacau.core.observability import observability

from ..domain.events import FeatureEvents as ObsEv
from ..domain.models import SheetModel
from ..domain.signals import signals
from .view import SheetCreateView, SheetsMenuView
from .viewmodel import SheetsViewModel


class SheetsController:
    def __init__(self) -> None:
        self.view      = SheetsMenuView()
        self.viewmodel = SheetsViewModel()
        self._setup_actions()
        self._load_saved_sheets()

    def _setup_actions(self) -> None:
        self.view.connect_triggered.connect(self._on_connect)
        self.view.sheet_selected.connect(self._on_select)
        self.view.sheet_remove_requested.connect(self._on_remove_requested)
        bus.app_init_finished.connect(self._on_init_finished)
        bus.sheet_connected.connect(self._on_connected)
        bus.sheet_selected.connect(self._on_selected)
        bus.sheet_renamed.connect(self._on_renamed)
        bus.sheet_removed.connect(self._on_removed)
        signals.error.connect(self._on_error)

    def _load_saved_sheets(self) -> None:
        for sheet in self.viewmodel.load_all():
            self.view.add_or_update_sheet(sheet.name, sheet.sheet_id)

    def _on_connect(self) -> None:
        dialog = SheetCreateView()
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return

        link = dialog.link
        name = dialog.name

        model = self.viewmodel.find_by_link(link)
        if model:
            return self._update_sheet_name_if_needed(model)

        self.viewmodel.connect(link, name)

    def _update_sheet_name_if_needed(self, model: SheetModel) -> None:
        new_name = self._show_existing_dialog(model)
        if new_name is None:
            return
        self.viewmodel.update_name(model.sheet_id, new_name)

    def _show_existing_dialog(self, model: SheetModel) -> str | None:
        message = DSDialogModel(
            strings.DLG_PLANILHA_EXISTENTE_TITULO,
            strings.DLG_PLANILHA_EXISTENTE_MSG.format(nome=model.name),
            DSStatusType.WARNING,
        )
        if not DSDialog.confirm(None, message, strings.DLG_ACAO_RENOMEAR):
            return None
        return self._ask_new_name(model.name)

    def _ask_new_name(self, current_name: str) -> str | None:
        field = DSTextInput(strings.DLG_RENOMEAR_MSG, text=current_name)

        def validate(_: DSDialog) -> bool:
            if field.text.strip():
                return True
            field.set_status(DSStatusType.ERROR, strings.DLG_RENOMEAR_VAZIO)
            return False

        dialog = DSDialog(
            None,
            title=strings.DLG_RENOMEAR_TITULO,
            model=DSDialogModel(
                strings.DLG_RENOMEAR_TITULO, strings.DLG_RENOMEAR_DESC, status=None
            ),
            content=field,
            actions=[
                DSDialogAction(
                    strings.BTN_SALVAR,
                    DSDialogActionRole.PRIMARY,
                    default=True,
                    on_trigger=validate,
                ),
                DSDialogAction(strings.BTN_CANCELAR, DSDialogActionRole.CANCEL),
            ],
        )
        if not dialog.exec():
            return None
        return field.text.strip()

    def _on_remove_requested(self, sheet_id: str, name: str) -> None:
        model = DSDialogModel(
            strings.DLG_REMOVER_PLANILHA_TITULO,
            strings.DLG_REMOVER_PLANILHA_MSG.format(nome=name),
            DSStatusType.WARNING,
        )
        if DSDialog.confirm(None, model, strings.DLG_ACAO_REMOVER, destructive=True):
            self.viewmodel.remove(sheet_id)

    def _on_init_finished(self) -> None:
        if session.active_sheet_id:
            self.view.set_active(session.active_sheet_id)

    def _on_select(self, sheet_id: str) -> None:
        self.viewmodel.select(sheet_id)

    def _on_renamed(self, sheet: SheetModel) -> None:
        self.view.add_or_update_sheet(sheet.name, sheet.sheet_id)
        observability.log(ObsEv.SHEET_RENAMED)

    def _on_removed(self, sheet: SheetModel) -> None:
        self.view.remove_sheet(sheet.sheet_id)
        observability.log(ObsEv.SHEET_REMOVED)

    def _on_connected(self, sheet: SheetModel) -> None:
        self.view.add_or_update_sheet(sheet.name, sheet.sheet_id)
        self.view.set_active(sheet.sheet_id)
        observability.log(ObsEv.SHEET_CONNECTED)

    def _on_selected(self, sheet: SheetModel) -> None:
        self.view.set_active(sheet.sheet_id)
        observability.log(ObsEv.SHEET_SELECTED)

    def _on_error(self, error: ErrorModel) -> None:
        DSDialog.message(None, error.to_popup())
        observability.log(ObsEv.SHEET_ERROR)

