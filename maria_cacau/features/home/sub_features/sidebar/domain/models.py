from collections.abc import Callable
from dataclasses import dataclass
from enum import Enum

from mc_designsystem.tokens import DSIcon
from PyQt6.QtWidgets import QWidget


class SidebarItem(Enum):
    PRODUCTS   = 'products'
    DELIVERIES = 'deliveries'


@dataclass(frozen=True)
class SidebarItemModel:
    """`make_screen` cria a tela do item; só é chamada na primeira vez que o item é aberto."""

    item: SidebarItem
    title: str
    icon: DSIcon
    make_screen: Callable[[], QWidget]
