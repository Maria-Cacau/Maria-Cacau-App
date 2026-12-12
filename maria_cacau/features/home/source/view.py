from PyQt6.QtWidgets import QHBoxLayout, QWidget

from .models import HomeFeaturesModel


class HomeView(QWidget):
    def setup_layout(self, features: HomeFeaturesModel) -> None:
        main_layout = QHBoxLayout(self)
        main_layout.addWidget(features.summary, stretch=1)
        main_layout.addWidget(features.deliveries, stretch=1)
