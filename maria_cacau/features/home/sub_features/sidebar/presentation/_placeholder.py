from mc_designsystem.components import DSLabel
from mc_designsystem.tokens import DSLabelStyle, DSPalette, qss_color
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QVBoxLayout, QWidget

_OBJECT_NAME = 'placeholderScreen'


class PlaceholderScreen(QWidget):
    """Tela provisória do shell, substituída pelas telas reais."""

    def __init__(self, text: str) -> None:
        super().__init__()
        self.setObjectName(_OBJECT_NAME)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setStyleSheet(
            f'#{_OBJECT_NAME} {{ background: {qss_color(DSPalette().canvas)}; }}'
        )

        layout = QVBoxLayout(self)
        layout.addWidget(DSLabel(text, DSLabelStyle.body), alignment=Qt.AlignmentFlag.AlignCenter)


class PlaceholderController:
    def __init__(self, text: str) -> None:
        self.view = PlaceholderScreen(text)
