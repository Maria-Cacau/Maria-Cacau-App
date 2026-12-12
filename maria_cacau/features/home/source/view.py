from mc_designsystem.components import (DSAvatarProfile, DSImage, DSNavGroup,
                                        DSNavItem, DSSidebar)
from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import QHBoxLayout, QStackedWidget, QVBoxLayout, QWidget

from maria_cacau.assets import strings

from .models import HomeFeaturesModel, HomeScreenModel, SidebarItem


class HomeView(QWidget):
    item_selected = pyqtSignal(SidebarItem)

    def __init__(self) -> None:
        super().__init__()
        self._pages: dict[SidebarItem, QWidget] = {}
        self._stack = QStackedWidget()

    def setup_layout(self, features: HomeFeaturesModel) -> None:
        sidebar = self._make_sidebar(features.screens)
        sidebar.item_selected.connect(self.item_selected.emit)
        self._sidebar = sidebar

        for screen in features.screens:
            self._pages[screen.item] = screen.widget
            self._stack.addWidget(screen.widget)

        body = QHBoxLayout()
        body.setContentsMargins(0, 0, 0, 0)
        body.setSpacing(0)
        body.addWidget(sidebar)
        body.addWidget(self._stack, stretch=1)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        main_layout.addLayout(body, stretch=1)
        main_layout.addWidget(features.status_bar)

    def show_screen(self, item: SidebarItem) -> None:
        self._sidebar.set_current(item)
        self._stack.setCurrentWidget(self._pages[item])

    def _make_sidebar(self, screens: list[HomeScreenModel]) -> DSSidebar:
        header = DSAvatarProfile(
            strings.HOME_PROFILE_TITLE,
            strings.HOME_PROFILE_SUBTITLE,
            initials=strings.HOME_PROFILE_INITIALS,
        )
        items = [DSNavItem(s.item, s.title, DSImage.from_icon(s.icon)) for s in screens]
        return DSSidebar(header=header, groups=[DSNavGroup(strings.HOME_GROUP_QUERIES, items)])
