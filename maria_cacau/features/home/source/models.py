from dataclasses import dataclass
from enum import Enum

from PyQt6.QtWidgets import QWidget


class HomeScreen(Enum):
    PRODUCTS   = 'products'
    DELIVERIES = 'deliveries'


@dataclass
class HomeFeaturesModel:
    products: QWidget
    deliveries: QWidget
    status_bar: QWidget
