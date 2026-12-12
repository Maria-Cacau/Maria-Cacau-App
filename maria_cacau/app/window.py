from mc_designsystem.components import (DSAvatarProfile, DSImage, DSNavGroup,
                                        DSNavItem, DSSidebar)
from mc_designsystem.tokens import DSIcon
from PyQt6.QtCore import QRect
from PyQt6.QtWidgets import (QApplication, QHBoxLayout, QMainWindow, QMenuBar,
                             QStackedWidget, QVBoxLayout, QWidget)

from maria_cacau.assets import strings
from maria_cacau.features import StatusBarController

from .handler import MenuHandler
from .placeholder import PlaceholderScreen
from .screen import AppScreen


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()

        self._menu       = MenuHandler()
        self._status_bar = StatusBarController()
        self._pages: dict[AppScreen, int] = {}

        self._setup_window()

    def _setup_window(self) -> None:
        screen = QApplication.primaryScreen().availableGeometry()
        self.setWindowTitle(strings.APP_TITLE)
        self.setMinimumSize(screen.width() - 300, screen.height() - 200)
        self.showMaximized()

        self.setCentralWidget(self._build_content())
        self._setup_menus(screen)

    def _build_content(self) -> QWidget:
        self._stack   = QStackedWidget()
        self._sidebar = self._build_sidebar()

        for screen, text in ((AppScreen.PRODUCTS,   strings.SHELL_PLACEHOLDER_ONE),
                             (AppScreen.DELIVERIES, strings.SHELL_PLACEHOLDER_TWO)):
            self._pages[screen] = self._stack.addWidget(PlaceholderScreen(text))

        self._sidebar.item_selected.connect(self._on_screen_selected)
        self._sidebar.set_current(AppScreen.PRODUCTS)

        body = QHBoxLayout()
        body.setContentsMargins(0, 0, 0, 0)
        body.setSpacing(0)
        body.addWidget(self._sidebar)
        body.addWidget(self._stack, 1)

        root = QVBoxLayout()
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)
        root.addLayout(body, 1)
        root.addWidget(self._status_bar.view)

        container = QWidget()
        container.setLayout(root)
        return container

    def _build_sidebar(self) -> DSSidebar:
        header = DSAvatarProfile(
            strings.SHELL_PROFILE_TITLE,
            strings.SHELL_PROFILE_SUBTITLE,
            initials=strings.SHELL_PROFILE_INITIALS,
        )
        group = DSNavGroup(strings.SHELL_GROUP_QUERIES, [
            DSNavItem(AppScreen.PRODUCTS,   strings.SHELL_NAV_PRODUCTS,   DSImage.from_icon(DSIcon.PRODUCTS)),
            DSNavItem(AppScreen.DELIVERIES, strings.SHELL_NAV_DELIVERIES, DSImage.from_icon(DSIcon.DELIVERY)),
        ])
        return DSSidebar(header=header, groups=[group])

    def _on_screen_selected(self, screen: AppScreen) -> None:
        self._stack.setCurrentIndex(self._pages[screen])

    def _setup_menus(self, screen: QRect) -> None:
        menubar = QMenuBar(self)
        menubar.setGeometry(0, 0, screen.width(), 22)
        self.setMenuBar(menubar)
        self._menu.setup_menus(menubar)
