from mc_designsystem.tokens import DSIcon

from maria_cacau.assets import strings

from ..domain.models import SidebarItem, SidebarItemModel
from ._placeholder import PlaceholderScreen


def make_sidebar_items() -> list[SidebarItemModel]:
    """Itens da sidebar, na ordem em que aparecem, cada um com a fábrica da tela que exibe."""
    return [
        SidebarItemModel(
            item        = SidebarItem.PRODUCTS,
            title       = strings.SIDEBAR_NAV_PRODUCTS,
            icon        = DSIcon.PRODUCTS,
            make_screen = lambda: PlaceholderScreen(strings.HOME_PLACEHOLDER_ONE),
        ),
        SidebarItemModel(
            item        = SidebarItem.DELIVERIES,
            title       = strings.SIDEBAR_NAV_DELIVERIES,
            icon        = DSIcon.DELIVERY,
            make_screen = lambda: PlaceholderScreen(strings.HOME_PLACEHOLDER_TWO),
        ),
    ]
