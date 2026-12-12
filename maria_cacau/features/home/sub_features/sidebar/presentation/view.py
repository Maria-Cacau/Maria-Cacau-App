from mc_designsystem.components import (DSAvatarProfile, DSImage, DSNavGroup,
                                        DSNavItem, DSSidebar)

from maria_cacau.assets import strings

from ..domain.models import SidebarItem, SidebarItemModel


class SidebarView(DSSidebar):
    def __init__(self) -> None:
        super().__init__(header=DSAvatarProfile(
            strings.SIDEBAR_PROFILE_TITLE,
            strings.SIDEBAR_PROFILE_SUBTITLE,
            initials=strings.SIDEBAR_PROFILE_INITIALS,
        ))

    def setup_items(self, items: list[SidebarItemModel]) -> None:
        nav_items = [DSNavItem(i.item, i.title, DSImage.from_icon(i.icon)) for i in items]
        self.add_group(strings.SIDEBAR_GROUP_QUERIES, nav_items)

    def select(self, item: SidebarItem) -> None:
        self.set_current(item)
