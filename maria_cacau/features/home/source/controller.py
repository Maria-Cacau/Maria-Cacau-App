from mc_designsystem.tokens import DSIcon

from maria_cacau.assets import strings
from maria_cacau.features.status_bar import StatusBarController

from ._placeholder import PlaceholderScreen
from .models import HomeFeaturesModel, HomeScreenModel, SidebarItem
from .view import HomeView


class HomeController:
    def __init__(self) -> None:
        self._status_bar = StatusBarController()

        self.view = HomeView()
        self.setup_view()

    def setup_view(self) -> None:
        features = HomeFeaturesModel(
            screens = [
                HomeScreenModel(
                    item   = SidebarItem.PRODUCTS,
                    title  = strings.HOME_NAV_PRODUCTS,
                    icon   = DSIcon.PRODUCTS,
                    widget = PlaceholderScreen(strings.HOME_PLACEHOLDER_ONE),
                ),
                HomeScreenModel(
                    item   = SidebarItem.DELIVERIES,
                    title  = strings.HOME_NAV_DELIVERIES,
                    icon   = DSIcon.DELIVERY,
                    widget = PlaceholderScreen(strings.HOME_PLACEHOLDER_TWO),
                ),
            ],
            status_bar = self._status_bar.view,
        )

        self.view.setup_layout(features)
        self.view.item_selected.connect(self.view.show_screen)
        self.view.show_screen(SidebarItem.PRODUCTS)
