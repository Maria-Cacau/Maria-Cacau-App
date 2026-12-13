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


class DeliveriesId(StrEnum):
    DATE = "deliveries.date"
    QUERY = "deliveries.query"
    CLEAR = "deliveries.clear"
    COPY = "deliveries.copy"
    SAVE = "deliveries.save"
    EMPTY_STATE = "deliveries.empty_state"
    STAT_TOTAL = "deliveries.stat_total"
    STAT_PENDENT = "deliveries.stat_pendent"
    STAT_CARRIERS = "deliveries.stat_carriers"
    CHART = "deliveries.chart"
    TABLE = "deliveries.table"
    NO_PENDENT = "deliveries.no_pendent"


class SidebarId(StrEnum):
    ROOT = "sidebar"
