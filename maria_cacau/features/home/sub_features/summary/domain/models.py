"""Models utilizados no módulo de resumo de produtos."""

from dataclasses import dataclass, field

from maria_cacau.assets import strings
from maria_cacau.core.helpers import format_int


@dataclass(frozen=True)
class ProductRowModel:
    name: str
    quantity: int

    @property
    def quantity_label(self) -> str:
        """Quantidade com separador de milhar: 1234 → "1.234"."""
        return format_int(self.quantity)

    @property
    def total_label(self) -> str:
        """Quantidade com unidade, usada na tabela do período."""
        return strings.PRODUCTS_QUANTITY.format(quantity=self.quantity_label)


@dataclass
class OrderModel:
    number: str
    phone: str
    delivery_type: str
    delivery_date: str
    products: list[ProductRowModel] = field(default_factory=list)


@dataclass
class DayModel:
    date: str
    orders: list[OrderModel]
    products: list[ProductRowModel]

    @property
    def orders_label(self) -> str:
        """Contagem de pedidos do dia: "3 pedido(s)"."""
        return strings.PRODUCTS_ORDERS_COUNT.format(count=len(self.orders))


@dataclass(frozen=True)
class SummaryStatsModel:
    orders: int
    items: int
    unique_products: int

    @property
    def orders_label(self) -> str:
        return format_int(self.orders)

    @property
    def items_label(self) -> str:
        return format_int(self.items)

    @property
    def unique_products_label(self) -> str:
        return format_int(self.unique_products)

    @property
    def total_items_label(self) -> str:
        """Total geral de unidades para o rodapé da tabela do período."""
        return strings.PRODUCTS_TOTAL_QUANTITY.format(quantity=self.items_label)


@dataclass
class ProductsSummaryModel:
    start: str
    end: str
    stats: SummaryStatsModel
    products: list[ProductRowModel]
    days: list[DayModel]
    report: str
