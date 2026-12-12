from PyQt6.QtWidgets import QHBoxLayout, QStackedWidget, QVBoxLayout, QWidget

from ..sub_features.sidebar.domain import SidebarItem
from .models import HomeFeaturesModel


class HomeView(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self._pages: dict[SidebarItem, QWidget] = {}
        self._stack = QStackedWidget()

    def setup_layout(self, features: HomeFeaturesModel) -> None:
        for item in features.items:
            self._pages[item.item] = item.screen
            self._stack.addWidget(item.screen)

        body = QHBoxLayout()
        body.setContentsMargins(0, 0, 0, 0)
        body.setSpacing(0)
        body.addWidget(features.sidebar)
        body.addWidget(self._stack, stretch=1)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        main_layout.addLayout(body, stretch=1)
        main_layout.addWidget(features.status_bar)

    def show_screen(self, item: SidebarItem) -> None:
        self._stack.setCurrentWidget(self._pages[item])
