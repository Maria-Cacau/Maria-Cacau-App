from PyQt6.QtCore import QUrl
from PyQt6.QtGui import QAction, QDesktopServices
from PyQt6.QtWidgets import QMenu, QMenuBar

from maria_cacau.assets import strings
from maria_cacau.features import AuthController, SheetsController


class MenuHandler:
    def __init__(self) -> None:
        self._auth   = AuthController()
        self._sheets = SheetsController()

    def setup_menus(self, menubar: QMenuBar) -> None:
        menubar.addMenu(self._sheets.view)
        menubar.addMenu(self._auth.view)
        self._create_help_menu(menubar)

    def _create_help_menu(self, menubar: QMenuBar) -> None:
        help_menu = QMenu(strings.MNU_AJUDA, menubar)
        menubar.addAction(help_menu.menuAction())

        self._create_url_action(help_menu, strings.ACT_DOCUMENTACAO, strings.URL_DOCUMENTACAO)
        self._create_url_action(help_menu, strings.ACT_LANÇAMENTO, strings.URL_LANÇAMENTO)
        self._create_url_action(help_menu, strings.ACT_REPORTAR_PROBLEMA, strings.URL_REPORTAR_PROBLEMA)
    
    def _create_url_action(self, menu: QMenu, title: str, url: str) -> None:
        action = QAction(title, menu)
        action.triggered.connect(lambda: QDesktopServices.openUrl(QUrl(url)))
        menu.addAction(action)
