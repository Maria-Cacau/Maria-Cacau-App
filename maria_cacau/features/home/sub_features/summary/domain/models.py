"""Models utilizados no módulo de resumo de produtos."""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class ProductRowModel:
    name: str
    quantity: int


@dataclass
class OrderDetail:
    number: str
    phone: str
    delivery_type: str
    delivery_date: str
    products: list[ProductRowModel] = field(default_factory=list)


@dataclass
class DaySummary:
    date: str
    orders: list[OrderDetail]
    products: list[ProductRowModel]


@dataclass(frozen=True)
class SummaryStatsModel:
    orders: int
    items: int
    unique_products: int


@dataclass
class ProductsSummaryModel:
    start: str
    end: str
    stats: SummaryStatsModel
    products: list[ProductRowModel]
    days: list[DaySummary]
    report: str
