"""View da feature Summary: resumo de produtos por período."""

from datetime import date, timedelta

from mc_designsystem.components import (DSButton, DSButtonState, DSButtonType,
                                        DSButtonWidth, DSDateInput,
                                        DSEmptyState, DSImage, DSInputGroup,
                                        DSLabel, DSPalette, DSSectionHeader,
                                        DSStatCard, DSTable, DSTableColumn,
                                        DSCellKind)
from mc_designsystem.helpers.scrollbar import (ds_scrollbar_setup,
                                               ds_scrollbar_style)
from mc_designsystem.tokens import (LAYOUT, DSIcon, DSLabelStyle,
                                    DSStatusType, qss_color)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (QFrame, QHBoxLayout, QScrollArea, QVBoxLayout,
                             QWidget)

from maria_cacau.assets import strings
from maria_cacau.design_system_legacy.components import DSDialog

from ..domain.models import ProductsSummaryModel

_DATE_FORMAT = "%d/%m/%Y"
_CONTENT_NAME = "summaryContent"


class SummaryView(QWidget):
    generate_report = pyqtSignal()
    clear_report    = pyqtSignal()
    copy_report     = pyqtSignal()
    save_report     = pyqtSignal()

    def __init__(self) -> None:
        super().__init__()
        self._palette = DSPalette()
        self._setup_ui()

    ## MARK: - Life Cycle

    def _setup_ui(self) -> None:
        self._setup_components()
        self._setup_layout()
        self._update_buttons_state(False)
        self._show_result(False)

    def _setup_components(self) -> None:
        self.popup = DSDialog()

        week_start, week_end = _current_week()
        self._date_start = DSDateInput(strings.PRODUCTS_DATE_START, week_start)
        self._date_end   = DSDateInput(strings.PRODUCTS_DATE_END, week_end)

        self._but_query = DSButton(
            strings.PRODUCTS_QUERY,
            DSButtonType.PRIMARY,
            image=DSImage.from_icon(DSIcon.SEARCH),
        )
        self._but_query.set_action(self.generate_report.emit)

        self._but_clear = DSButton(strings.PRODUCTS_CLEAR, DSButtonType.SECONDARY)
        self._but_clear.set_action(self.clear_report.emit)

        self._but_save = DSButton(
            strings.BTN_SALVAR,
            DSButtonType.SECONDARY,
            image=DSImage.from_icon(DSIcon.SAVE),
        )
        self._but_save.set_action(self.save_report.emit)

        self._but_copy = DSButton(
            strings.BTN_COPIAR,
            DSButtonType.SECONDARY,
            DSButtonWidth.AUTO,
            image=DSImage.from_icon(DSIcon.COPY),
        )
        self._but_copy.set_action(self.copy_report.emit)

        self._filters = DSInputGroup(
            inputs=[self._date_start, self._date_end],
            actions=[self._but_query, self._but_clear],
            trailing=[self._but_save],
        )
        self._filters.set_submit_action(self._but_query)

        self._empty_state = DSEmptyState(
            strings.PRODUCTS_EMPTY,
            image=DSImage.from_icon(DSIcon.MONITOR),
        )

        self._stat_orders = DSStatCard(
            strings.PRODUCTS_STAT_ORDERS, "0", strings.PRODUCTS_STAT_ORDERS_SUB
        )
        self._stat_items = DSStatCard(
            strings.PRODUCTS_STAT_ITEMS,
            "0",
            strings.PRODUCTS_STAT_ITEMS_SUB,
            accent=DSStatusType.SUCCESS.color,
        )
        self._stat_unique = DSStatCard(
            strings.PRODUCTS_STAT_UNIQUE,
            "0",
            strings.PRODUCTS_STAT_UNIQUE_SUB,
            accent=DSStatusType.INFO.color,
        )

        self._section = DSSectionHeader(strings.PRODUCTS_SECTION_ALL)
        self._section.add_action(self._but_copy)

        self._table = DSTable([
            DSTableColumn(strings.PRODUCTS_COLUMN_PRODUCT, stretch=True),
            DSTableColumn(
                strings.PRODUCTS_COLUMN_TOTAL,
                kind=DSCellKind.NUMBER,
                align=Qt.AlignmentFlag.AlignRight,
                width=160,
            ),
        ])

    def _setup_layout(self) -> None:
        self._result = QWidget()
        stats = QHBoxLayout()
        stats.setSpacing(LAYOUT.space16)
        for card in (self._stat_orders, self._stat_items, self._stat_unique):
            stats.addWidget(card)

        result_layout = QVBoxLayout(self._result)
        result_layout.setContentsMargins(0, 0, 0, 0)
        result_layout.setSpacing(LAYOUT.space16)
        result_layout.addLayout(stats)
        result_layout.addWidget(self._section)
        result_layout.addWidget(self._table)

        content = QWidget()
        content.setObjectName(_CONTENT_NAME)
        content.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        content.setStyleSheet(
            f"#{_CONTENT_NAME} {{ background: {qss_color(self._palette.canvas)}; }}"
        )

        layout = QVBoxLayout(content)
        layout.setContentsMargins(
            LAYOUT.space32, LAYOUT.space24, LAYOUT.space32, LAYOUT.space24
        )
        layout.setSpacing(LAYOUT.space20)
        layout.addLayout(self._make_header())
        layout.addWidget(self._filters)
        layout.addWidget(self._empty_state)
        layout.addWidget(self._result)
        layout.addStretch(1)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        ds_scrollbar_setup(scroll)
        scroll.setStyleSheet(
            f"QScrollArea {{ background: {qss_color(self._palette.canvas)}; border: none; }}"
            + ds_scrollbar_style(self._palette)
        )
        scroll.setWidget(content)

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.addWidget(scroll)

    def _make_header(self) -> QVBoxLayout:
        header = QVBoxLayout()
        header.setSpacing(LAYOUT.space4)
        header.addWidget(DSLabel(strings.PRODUCTS_TITLE, DSLabelStyle.title))
        header.addWidget(DSLabel(strings.PRODUCTS_SUBTITLE, DSLabelStyle.body_muted))
        return header

    ## MARK: - Private

    def _update_buttons_state(self, enabled: bool) -> None:
        state = DSButtonState.DEFAULT if enabled else DSButtonState.DISABLED
        self._but_copy.update_state(state)
        self._but_save.update_state(state)

    def _show_result(self, visible: bool) -> None:
        self._result.setVisible(visible)
        self._empty_state.setVisible(not visible)

    ## MARK: - Public

    def get_date_range(self) -> tuple[str, str]:
        return (
            self._date_start.date.strftime(_DATE_FORMAT),
            self._date_end.date.strftime(_DATE_FORMAT),
        )

    def update_data(self, data: ProductsSummaryModel) -> None:
        stats = data.stats
        self._stat_orders.set_value(_number(stats.orders), strings.PRODUCTS_STAT_ORDERS_SUB)
        self._stat_items.set_value(_number(stats.items), strings.PRODUCTS_STAT_ITEMS_SUB)
        self._stat_unique.set_value(_number(stats.unique_products), strings.PRODUCTS_STAT_UNIQUE_SUB)

        self._table.set_rows([
            (p.name, strings.PRODUCTS_QUANTITY.format(quantity=_number(p.quantity)))
            for p in data.products
        ])
        self._table.footer_row = (
            strings.PRODUCTS_TOTAL_LABEL,
            strings.PRODUCTS_TOTAL_QUANTITY.format(quantity=_number(stats.items)),
        )

        self._show_result(True)
        self._update_buttons_state(True)
        self.activate_button_state()

    def activate_button_state(self) -> None:
        self._but_query.update_state(DSButtonState.DEFAULT)

    def prepare_to_fetch(self) -> None:
        self._but_query.update_state(DSButtonState.LOADING)

    def clear_content(self) -> None:
        week_start, week_end = _current_week()
        self._date_start.set_date(week_start)
        self._date_end.set_date(week_end)
        self._show_result(False)
        self._update_buttons_state(False)


def _current_week() -> tuple[date, date]:
    monday = date.today() - timedelta(days=date.today().weekday())
    return monday, monday + timedelta(days=6)


def _number(value: int) -> str:
    return f"{value:,}".replace(",", ".")
