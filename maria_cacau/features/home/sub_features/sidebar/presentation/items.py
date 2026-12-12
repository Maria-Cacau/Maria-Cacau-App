from mc_designsystem.tokens import DSIcon

from maria_cacau.assets import strings

from ..domain.models import SidebarItem, SidebarItemModel
from ._placeholder import PlaceholderScreen


def make_sidebar_items() -> list[SidebarItemModel]:
    """Itens da sidebar, na ordem em que aparecem, cada um já com a tela que exibe."""
    return [
        SidebarItemModel(
            item   = SidebarItem.PRODUCTS,
            title  = strings.SIDEBAR_NAV_PRODUCTS,
            icon   = DSIcon.PRODUCTS,
            screen = PlaceholderScreen(strings.HOME_PLACEHOLDER_ONE),
        ),
        SidebarItemModel(
            item   = SidebarItem.DELIVERIES,
            title  = strings.SIDEBAR_NAV_DELIVERIES,
            icon   = DSIcon.DELIVERY,
            screen = PlaceholderScreen(strings.HOME_PLACEHOLDER_TWO),
        ),
    ]
