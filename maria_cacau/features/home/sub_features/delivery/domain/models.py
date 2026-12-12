"""Models utilizados no módulo de resumo de entregas."""

from dataclasses import dataclass


@dataclass
class DeliveryCount:
    type: str
    count: int


@dataclass
class DeliveriesSummary:
    unique: int
    total: int
    deliveries: list[DeliveryCount]


@dataclass(frozen=True)
class PendentRowModel:
    number: str
    name: str
    phone: str
    delivery_type: str
    amount_pendent: float


@dataclass
class DeliveryModel:
    deliveries: DeliveriesSummary
    pendent_orders: list[PendentRowModel]


@dataclass(frozen=True)
class DeliveryStatsModel:
    total: int
    pendent: int
    carriers: int


@dataclass
class DeliverySummaryModel:
    date: str
    stats: DeliveryStatsModel
    pendent_orders: list[PendentRowModel]
    report: str
