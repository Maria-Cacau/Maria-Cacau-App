from PyQt6.QtWidgets import QWidget

from ..domain.items import make_sidebar_items
from ..domain.models import SidebarItemModel
from .view import SidebarView


class SidebarController:
    def __init__(self, products: QWidget, deliveries: QWidget) -> None:
        self.items: list[SidebarItemModel] = make_sidebar_items(products, deliveries)

        self.view = SidebarView()
        self.view.setup_items(self.items)
