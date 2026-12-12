from maria_cacau.assets import strings
from maria_cacau.features.status_bar import StatusBarController

from .models import HomeFeaturesModel, HomeScreen
from ._placeholder import PlaceholderScreen
from .view import HomeView


class HomeController:
    def __init__(self) -> None:
        self._status_bar = StatusBarController()

        self.view = HomeView()
        self.setup_view()

    def setup_view(self) -> None:
        features = HomeFeaturesModel(
            products   = PlaceholderScreen(strings.HOME_PLACEHOLDER_ONE),
            deliveries = PlaceholderScreen(strings.HOME_PLACEHOLDER_TWO),
            status_bar = self._status_bar.view,
        )

        self.view.setup_layout(features)
        self.view.screen_selected.connect(self.view.show_screen)
        self.view.show_screen(HomeScreen.PRODUCTS)
