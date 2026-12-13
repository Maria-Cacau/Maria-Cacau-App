"""View da feature Configurações: planilhas conectadas e certificado de acesso."""

from collections.abc import Callable

from mc_designsystem.components import (DSButton, DSButtonState, DSButtonType,
                                        DSButtonWidth, DSCellKind, DSContainer,
                                        DSDetailList, DSDetailRow, DSEmptyState,
                                        DSImage, DSLabel, DSNotice,
                                        DSScrollArea, DSSectionHeader, DSTable,
                                        DSTableBadge, DSTableColumn,
                                        DSTextInput)
from mc_designsystem.tokens import (LAYOUT, DSIcon, DSLabelStyle,
                                    DSStatusType)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (QHBoxLayout, QTableView, QVBoxLayout, QWidget)

from maria_cacau.assets import strings

from ..domain.models import (CertificateModel, CertificateRowModel,
                             SettingsScreenModel, SheetRowModel)

_LABEL_WIDTH = 160
_ROW_SPACING = 4
_CARD_MARGINS = (18, 16, 18, 16)
_NAME_FIELD_WIDTH = 260
_ID_COLUMN_WIDTH = 260
_STATUS_COLUMN_WIDTH = 150
_ACTIONS_GAP = 7
_CELL_SIDE_PADDING = 13
_EMPTY_CARD_BOTTOM = LAYOUT.space24

_ACTIONS_KEY = "actions"
_BUTTON_WIDTH = DSButtonWidth.AUTO


class SettingsView(QWidget):
    connect_requested            = pyqtSignal()
    connect_submitted            = pyqtSignal(str, str)  # link, nome
    connect_cancelled            = pyqtSignal()
    use_requested                = pyqtSignal(str)       # sheet_id
    rename_requested             = pyqtSignal(str, str)  # sheet_id, nome atual
    rename_submitted             = pyqtSignal(str, str)  # sheet_id, novo nome
    rename_cancelled             = pyqtSignal()
    remove_requested             = pyqtSignal(str, str)  # sheet_id, nome
    select_certificate_requested = pyqtSignal()
    clear_certificate_requested  = pyqtSignal()

    def __init__(self) -> None:
        super().__init__()
        self._renaming_id: str | None = None
        self._setup_ui()

    ## MARK: - Life Cycle

    def _setup_ui(self) -> None:
        self._setup_components()
        self._setup_layout()

    def _setup_components(self) -> None:
        # Planilhas
        self._sheets_header = DSSectionHeader(strings.SETTINGS_SECTION_SHEETS)
        self._but_connect = DSButton(
            strings.SETTINGS_BTN_CONNECT,
            DSButtonType.PRIMARY,
            _BUTTON_WIDTH,
            image=DSImage.from_icon(DSIcon.PLUS),
        )
        self._but_connect.set_action(self.connect_requested.emit)
        self._sheets_header.add_action(self._but_connect)

        self._setup_connect_form()
        self._setup_rename_form()

        self._table = DSTable([
            DSTableColumn(strings.SETTINGS_COLUMN_NAME, stretch=True),
            DSTableColumn(strings.SETTINGS_COLUMN_ID, DSCellKind.MONO, width=_ID_COLUMN_WIDTH),
            DSTableColumn(strings.SETTINGS_COLUMN_STATUS, DSCellKind.BADGE, width=_STATUS_COLUMN_WIDTH),
            DSTableColumn(
                strings.SETTINGS_COLUMN_ACTIONS,
                align=Qt.AlignmentFlag.AlignRight,
                width=self._actions_width(),
                key=_ACTIONS_KEY,
            ),
        ])
        self._sheets_empty = DSEmptyState(
            strings.SETTINGS_SHEETS_EMPTY_TITLE,
            strings.SETTINGS_SHEETS_EMPTY_MESSAGE,
            image=DSImage.from_icon(DSIcon.SETTINGS),
            bordered=True,
        )

        # Segurança
        self._security_header = DSSectionHeader(strings.SETTINGS_SECTION_SECURITY)
        self._cert_details = DSDetailList(label_width=_LABEL_WIDTH, row_spacing=_ROW_SPACING)
        self._but_select_cert = DSButton(
            strings.SETTINGS_BTN_SELECT_CERT, DSButtonType.SECONDARY, _BUTTON_WIDTH
        )
        self._but_select_cert.set_action(self.select_certificate_requested.emit)
        self._but_clear_cert = DSButton(
            strings.SETTINGS_BTN_CLEAR_CERT, DSButtonType.DESTRUCTIVE, _BUTTON_WIDTH
        )
        self._but_clear_cert.set_action(self.clear_certificate_requested.emit)
        self._cert_card = DSContainer()

        self._cert_empty_state = DSEmptyState(
            strings.SETTINGS_CERT_EMPTY_TITLE,
            strings.SETTINGS_CERT_EMPTY_MESSAGE,
            image=DSImage.from_icon(DSIcon.WARNING),
        )
        self._but_pick_cert = DSButton(
            strings.SETTINGS_BTN_SELECT_CERT, DSButtonType.PRIMARY, _BUTTON_WIDTH
        )
        self._but_pick_cert.set_action(self.select_certificate_requested.emit)
        self._cert_empty_card = DSContainer()

    def _setup_connect_form(self) -> None:
        self._connect_title = DSLabel(strings.SETTINGS_CONNECT_TITLE, DSLabelStyle.overline)
        self._exists_notice = DSNotice(
            "", image=DSImage.from_icon(DSIcon.WARNING), status=DSStatusType.WARNING
        )
        self._link = DSTextInput(strings.SETTINGS_FIELD_LINK, placeholder=strings.DLG_CONECTAR_PLACEHOLDER_LINK)
        self._link.text_changed.connect(lambda _: self._clear_link_feedback())
        self._name = DSTextInput(strings.SETTINGS_FIELD_NAME, placeholder=strings.SETTINGS_PLACEHOLDER_NAME)
        self._name.text_changed.connect(lambda _: self._name.set_status(None))
        self._name.setFixedWidth(_NAME_FIELD_WIDTH)
        self._but_connect_save = DSButton(strings.BTN_SALVAR, DSButtonType.PRIMARY, _BUTTON_WIDTH)
        self._but_connect_save.set_action(self._emit_connect)
        self._but_connect_cancel = DSButton(strings.BTN_CANCELAR, DSButtonType.SECONDARY, _BUTTON_WIDTH)
        self._but_connect_cancel.set_action(self.connect_cancelled.emit)
        self._link.submitted.connect(lambda _: self._emit_connect())
        self._name.submitted.connect(lambda _: self._emit_connect())
        self._connect_card = DSContainer()

    def _setup_rename_form(self) -> None:
        self._rename_title = DSLabel(strings.SETTINGS_RENAME_TITLE, DSLabelStyle.overline)
        self._new_name = DSTextInput(strings.SETTINGS_FIELD_NEW_NAME)
        self._new_name.text_changed.connect(lambda _: self._new_name.set_status(None))
        self._new_name.setFixedWidth(_NAME_FIELD_WIDTH)
        self._new_name.submitted.connect(lambda _: self._emit_rename())
        self._but_rename_save = DSButton(strings.BTN_SALVAR, DSButtonType.PRIMARY, _BUTTON_WIDTH)
        self._but_rename_save.set_action(self._emit_rename)
        self._but_rename_cancel = DSButton(strings.BTN_CANCELAR, DSButtonType.SECONDARY, _BUTTON_WIDTH)
        self._but_rename_cancel.set_action(self.rename_cancelled.emit)
        self._rename_card = DSContainer()

    def _setup_layout(self) -> None:
        # Formulário de conexão
        connect_layout = self._card_layout(self._connect_card)
        connect_layout.addWidget(self._connect_title)
        connect_layout.addWidget(self._exists_notice)
        fields = QHBoxLayout()
        fields.setSpacing(LAYOUT.space14)
        fields.addWidget(self._link, 1, Qt.AlignmentFlag.AlignTop)
        fields.addWidget(self._name, 0, Qt.AlignmentFlag.AlignTop)
        connect_layout.addLayout(fields)
        connect_layout.addLayout(self._buttons_row(self._but_connect_save, self._but_connect_cancel))

        # Formulário de renomear
        rename_layout = self._card_layout(self._rename_card)
        rename_layout.addWidget(self._rename_title)
        rename_layout.addWidget(self._new_name)
        rename_layout.addLayout(self._buttons_row(self._but_rename_save, self._but_rename_cancel))

        # Certificado configurado
        cert_layout = QHBoxLayout(self._cert_card)
        cert_layout.setContentsMargins(*_CARD_MARGINS)
        cert_layout.setSpacing(LAYOUT.space16)
        cert_layout.addWidget(self._cert_details, 1, Qt.AlignmentFlag.AlignVCenter)
        cert_layout.addWidget(self._but_select_cert, 0, Qt.AlignmentFlag.AlignBottom)
        cert_layout.addWidget(self._but_clear_cert, 0, Qt.AlignmentFlag.AlignBottom)

        # Certificado ausente
        empty_layout = QVBoxLayout(self._cert_empty_card)
        empty_layout.setContentsMargins(0, 0, 0, _EMPTY_CARD_BOTTOM)
        empty_layout.setSpacing(LAYOUT.space16)
        empty_layout.addWidget(self._cert_empty_state)
        empty_layout.addWidget(self._but_pick_cert, 0, Qt.AlignmentFlag.AlignHCenter)

        sheets = QVBoxLayout()
        sheets.setSpacing(LAYOUT.space16)
        sheets.addWidget(self._sheets_header)
        sheets.addWidget(self._connect_card)
        sheets.addWidget(self._rename_card)
        sheets.addWidget(self._table)
        sheets.addWidget(self._sheets_empty)

        security = QVBoxLayout()
        security.setSpacing(LAYOUT.space16)
        security.addWidget(self._security_header)
        security.addWidget(self._cert_card)
        security.addWidget(self._cert_empty_card)

        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setContentsMargins(
            LAYOUT.space32, LAYOUT.space24, LAYOUT.space32, LAYOUT.space24
        )
        layout.setSpacing(LAYOUT.space24)
        layout.addLayout(self._make_header())
        layout.addLayout(sheets)
        layout.addLayout(security)
        layout.addStretch(1)

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.addWidget(DSScrollArea(content))

        self.hide_connect_form()
        self.hide_rename_form()

    def _make_header(self) -> QVBoxLayout:
        header = QVBoxLayout()
        header.setSpacing(LAYOUT.space4)
        header.addWidget(DSLabel(strings.SETTINGS_TITLE, DSLabelStyle.title))
        header.addWidget(DSLabel(strings.SETTINGS_SUBTITLE, DSLabelStyle.body_muted))
        return header

    ## MARK: - Private

    @staticmethod
    def _card_layout(card: DSContainer) -> QVBoxLayout:
        layout = QVBoxLayout(card)
        layout.setContentsMargins(*_CARD_MARGINS)
        layout.setSpacing(LAYOUT.space16)
        return layout

    @staticmethod
    def _buttons_row(*buttons: DSButton) -> QHBoxLayout:
        row = QHBoxLayout()
        row.setSpacing(_ACTIONS_GAP)
        row.addStretch(1)
        for button in buttons:
            row.addWidget(button)
        return row

    @staticmethod
    def _actions_width() -> int:
        labels = (
            (strings.SETTINGS_BTN_USE, DSButtonType.SECONDARY),
            (strings.SETTINGS_BTN_RENAME, DSButtonType.SECONDARY),
            (strings.SETTINGS_BTN_REMOVE, DSButtonType.DESTRUCTIVE),
        )
        widths = []
        for text, type in labels:
            probe = DSButton(text, type, _BUTTON_WIDTH)
            widths.append(max(probe.sizeHint().width(), probe.minimumWidth()))
        return sum(widths) + _ACTIONS_GAP * (len(widths) - 1) + 2 * _CELL_SIDE_PADDING

    @staticmethod
    def _action_button(
        text: str, type: DSButtonType, callback: Callable[[], None], enabled: bool = True
    ) -> DSButton:
        button = DSButton(text, type, _BUTTON_WIDTH)
        button.set_action(callback)
        if not enabled:
            button.update_state(DSButtonState.DISABLED)
        return button

    def _make_actions(self, row: SheetRowModel) -> QWidget:
        actions = QWidget()
        layout = QHBoxLayout(actions)
        layout.setContentsMargins(0, 0, _CELL_SIDE_PADDING, 1)
        layout.setSpacing(_ACTIONS_GAP)
        layout.addStretch(1)
        layout.addWidget(self._action_button(
            strings.SETTINGS_BTN_USE,
            DSButtonType.SECONDARY,
            lambda: self.use_requested.emit(row.sheet_id),
            enabled=not row.active,
        ))
        layout.addWidget(self._action_button(
            strings.SETTINGS_BTN_RENAME,
            DSButtonType.SECONDARY,
            lambda: self.rename_requested.emit(row.sheet_id, row.name),
        ))
        layout.addWidget(self._action_button(
            strings.SETTINGS_BTN_REMOVE,
            DSButtonType.DESTRUCTIVE,
            lambda: self.remove_requested.emit(row.sheet_id, row.name),
        ))
        return actions

    @staticmethod
    def _table_row(row: SheetRowModel) -> tuple:
        badge = DSTableBadge(strings.SETTINGS_BADGE_IN_USE, DSStatusType.SUCCESS) if row.active else ""
        return (row.name, row.sheet_id, badge, "")

    @staticmethod
    def _detail_row(row: CertificateRowModel) -> DSDetailRow:
        style = DSLabelStyle.mono if row.mono else DSLabelStyle.body
        return DSDetailRow(row.label, row.value, value_style=style)

    def _emit_connect(self) -> None:
        self.connect_submitted.emit(self._link.text, self._name.text)

    def _emit_rename(self) -> None:
        if self._renaming_id is not None:
            self.rename_submitted.emit(self._renaming_id, self._new_name.text)

    def _clear_link_feedback(self) -> None:
        self._link.set_status(None)
        self._exists_notice.setVisible(False)

    def _sync_connect_enabled(self) -> None:
        form_open = self._connect_card.isVisibleTo(self) or self._rename_card.isVisibleTo(self)
        self._but_connect.update_state(
            DSButtonState.DISABLED if form_open else DSButtonState.DEFAULT
        )

    def _show_sheets(self, rows: list[SheetRowModel]) -> None:
        self._table.setVisible(bool(rows))
        self._sheets_empty.setVisible(not rows)
        self._table.set_rows([self._table_row(row) for row in rows])
        view = self._table.findChild(QTableView)
        for index, row in enumerate(rows):
            view.setIndexWidget(
                self._table.cell_index(index, _ACTIONS_KEY), self._make_actions(row)
            )

    def _show_certificate(self, certificate: CertificateModel) -> None:
        self._cert_card.setVisible(certificate.configured)
        self._cert_empty_card.setVisible(not certificate.configured)
        self._cert_details.set_rows([self._detail_row(r) for r in certificate.rows])

    ## MARK: - Public

    def show_screen(self, screen: SettingsScreenModel) -> None:
        self._show_sheets(screen.sheets)
        self._show_certificate(screen.certificate)

    def show_connect_form(self) -> None:
        self.hide_rename_form()
        self._link.set_text("")
        self._name.set_text("")
        self._clear_link_feedback()
        self._name.set_status(None)
        self._connect_card.setVisible(True)
        self._sync_connect_enabled()

    def hide_connect_form(self) -> None:
        self._connect_card.setVisible(False)
        self.set_busy(False)
        self._sync_connect_enabled()

    def set_link_error(self, message: str) -> None:
        self._link.set_status(DSStatusType.ERROR, message)

    def set_name_error(self, message: str) -> None:
        self._name.set_status(DSStatusType.ERROR, message)

    def show_existing_notice(self, sheet_id: str, name: str) -> None:
        self._exists_notice.set_text(strings.SETTINGS_SHEET_EXISTS.format(name=name))
        self._exists_notice.set_trailing(self._action_button(
            strings.SETTINGS_BTN_RENAME,
            DSButtonType.SECONDARY,
            lambda: self.rename_requested.emit(sheet_id, name),
        ))
        self._exists_notice.setVisible(True)

    def show_rename_form(self, sheet_id: str, name: str) -> None:
        self.hide_connect_form()
        self._renaming_id = sheet_id
        self._new_name.set_text(name)
        self._new_name.set_status(None)
        self._rename_card.setVisible(True)
        self._sync_connect_enabled()

    def hide_rename_form(self) -> None:
        self._renaming_id = None
        self._rename_card.setVisible(False)
        self.set_busy(False)
        self._sync_connect_enabled()

    def set_rename_error(self, message: str) -> None:
        self._new_name.set_status(DSStatusType.ERROR, message)

    def set_busy(self, busy: bool) -> None:
        state = DSButtonState.LOADING if busy else DSButtonState.DEFAULT
        self._but_connect_save.update_state(state)
        self._but_rename_save.update_state(state)
        for field in (self._link, self._name, self._new_name):
            field.set_enabled(not busy)
