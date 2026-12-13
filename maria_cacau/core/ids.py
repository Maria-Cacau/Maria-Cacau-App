"""Identificadores estáveis dos componentes, usados para localizá-los nos testes de interface."""

from enum import StrEnum


class ProductsId(StrEnum):
    DATE_START = "products.date_start"
    DATE_END = "products.date_end"
    QUERY = "products.query"
    CLEAR = "products.clear"
    EMPTY_STATE = "products.empty_state"
    STAT_ORDERS = "products.stat_orders"
    STAT_ITEMS = "products.stat_items"
    STAT_UNIQUE = "products.stat_unique"
    TABLE = "products.table"
    COPY = "products.copy"
    SAVE = "products.save"
    TABS = "products.tabs"
    DAY = "products.day"
    ORDER = "products.order"


class ProductsTab(StrEnum):
    PERIOD = "period"
    DAY = "day"
    ORDER = "order"
