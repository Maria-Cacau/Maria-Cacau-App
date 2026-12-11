from PyQt6.QtGui import QPainter
from PyQt6.QtWidgets import QHBoxLayout, QWidget

from maria_cacau.design_system.v6.components import DSImage, DSImageAsset

from .models import HomeFeaturesModel


class HomeView(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self._pixmap = DSImage.from_asset(DSImageAsset.BACKGROUND).pixmap

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.drawPixmap(self.rect(), self._pixmap)

    def setup_layout(self, features: HomeFeaturesModel) -> None:
        main_layout = QHBoxLayout(self)
        main_layout.addWidget(features.summary, stretch=1)
        main_layout.addWidget(features.deliveries, stretch=1)
