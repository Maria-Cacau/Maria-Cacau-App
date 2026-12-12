from collections.abc import Callable
from dataclasses import dataclass
from enum import Enum
from typing import Protocol

from mc_designsystem.tokens import DSIcon
from PyQt6.QtWidgets import QWidget


class SidebarItem(Enum):
    PRODUCTS   = 'products'
    DELIVERIES = 'deliveries'


class SidebarScreen(Protocol):
    """Dono de uma tela da sidebar: o shell guarda o objeto inteiro para que o controller não seja coletado."""

    view: QWidget


@dataclass(frozen=True)
class SidebarItemModel:
    """`make_screen` cria a tela do item; só é chamada na primeira vez que o item é aberto."""

    item: SidebarItem
    title: str
    icon: DSIcon
    make_screen: Callable[[], SidebarScreen]
