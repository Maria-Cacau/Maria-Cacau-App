from mc_designsystem.tokens import DSIcon
from PyQt6.QtWidgets import QWidget

from maria_cacau.assets import strings

from .models import SidebarItem, SidebarItemModel


def make_sidebar_items(products: QWidget, deliveries: QWidget) -> list[SidebarItemModel]:
    """Itens da sidebar, na ordem em que aparecem; cada um aponta para a tela que exibe."""
    return [
        SidebarItemModel(
            item   = SidebarItem.PRODUCTS,
            title  = strings.SIDEBAR_NAV_PRODUCTS,
            icon   = DSIcon.PRODUCTS,
            screen = products,
        ),
        SidebarItemModel(
            item   = SidebarItem.DELIVERIES,
            title  = strings.SIDEBAR_NAV_DELIVERIES,
            icon   = DSIcon.DELIVERY,
            screen = deliveries,
        ),
    ]
