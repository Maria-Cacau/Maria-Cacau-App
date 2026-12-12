from maria_cacau.assets import strings
from maria_cacau.features.status_bar import StatusBarController

from ..sub_features import SidebarController
from ..sub_features.sidebar.domain import SidebarItem
from ._placeholder import PlaceholderScreen
from .models import HomeFeaturesModel
from .view import HomeView


class HomeController:
    def __init__(self) -> None:
        self._status_bar = StatusBarController()
        self._sidebar    = SidebarController(
            products   = PlaceholderScreen(strings.HOME_PLACEHOLDER_ONE),
            deliveries = PlaceholderScreen(strings.HOME_PLACEHOLDER_TWO),
        )

        self.view = HomeView()
        self.setup_view()

    def setup_view(self) -> None:
        features = HomeFeaturesModel(
            sidebar    = self._sidebar.view,
            items      = self._sidebar.items,
            status_bar = self._status_bar.view,
        )

        self.view.setup_layout(features)
        self._sidebar.view.item_selected.connect(self.on_item_selected)
        self.on_item_selected(SidebarItem.PRODUCTS)

    def on_item_selected(self, item: SidebarItem) -> None:
        self._sidebar.view.select(item)
        self.view.show_screen(item)
