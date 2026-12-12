from mc_designsystem.components import (DSAvatarProfile, DSImage, DSNavGroup,
                                        DSNavItem, DSSidebar)
from mc_designsystem.tokens import DSIcon
from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import QHBoxLayout, QStackedWidget, QVBoxLayout, QWidget

from maria_cacau.assets import strings

from .models import HomeFeaturesModel, HomeScreen


class HomeView(QWidget):
    screen_selected = pyqtSignal(HomeScreen)

    def __init__(self) -> None:
        super().__init__()
        self._pages: dict[HomeScreen, QWidget] = {}
        self._stack   = QStackedWidget()
        self._sidebar = self._make_sidebar()
        self._sidebar.item_selected.connect(self.screen_selected.emit)

    def setup_layout(self, features: HomeFeaturesModel) -> None:
        self._add_screen(HomeScreen.PRODUCTS,   features.products)
        self._add_screen(HomeScreen.DELIVERIES, features.deliveries)

        body = QHBoxLayout()
        body.setContentsMargins(0, 0, 0, 0)
        body.setSpacing(0)
        body.addWidget(self._sidebar)
        body.addWidget(self._stack, stretch=1)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        main_layout.addLayout(body, stretch=1)
        main_layout.addWidget(features.status_bar)

    def show_screen(self, screen: HomeScreen) -> None:
        self._sidebar.set_current(screen)
        self._stack.setCurrentWidget(self._pages[screen])

    def _add_screen(self, screen: HomeScreen, widget: QWidget) -> None:
        self._pages[screen] = widget
        self._stack.addWidget(widget)

    def _make_sidebar(self) -> DSSidebar:
        header = DSAvatarProfile(
            strings.HOME_PROFILE_TITLE,
            strings.HOME_PROFILE_SUBTITLE,
            initials=strings.HOME_PROFILE_INITIALS,
        )
        group = DSNavGroup(strings.HOME_GROUP_QUERIES, [
            DSNavItem(HomeScreen.PRODUCTS,   strings.HOME_NAV_PRODUCTS,   DSImage.from_icon(DSIcon.PRODUCTS)),
            DSNavItem(HomeScreen.DELIVERIES, strings.HOME_NAV_DELIVERIES, DSImage.from_icon(DSIcon.DELIVERY)),
        ])
        return DSSidebar(header=header, groups=[group])
