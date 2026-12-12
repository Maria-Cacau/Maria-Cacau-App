"""Caso de uso: agrega pedidos do período em resumo de produtos por dia e global."""

from collections import defaultdict

from ..data.repository import SummaryRepository
from .models import (DaySummary, OrderDetail, ProductRowModel,
                     ProductsSummaryModel, SummaryStatsModel)

_DIVIDER = "\n\n" + "-" * 55


class SummaryUseCase:
    def __init__(self) -> None:
        self._repo = SummaryRepository()

    def get_summary(self, start: str, end: str) -> ProductsSummaryModel:
        orders = self._repo.get_by_period(start, end)
        return self._build_summary(orders, start, end)

    def _build_summary(
        self, orders: list[OrderDetail], start: str, end: str
    ) -> ProductsSummaryModel:
        by_day: dict[str, list[OrderDetail]] = defaultdict(list)
        for order in orders:
            by_day[order.delivery_date].append(order)

        global_totals: dict[str, int] = defaultdict(int)
        days: list[DaySummary] = []

        for date, day_orders in by_day.items():
            day_totals: dict[str, int] = defaultdict(int)

            for order in day_orders:
                for product in order.products:
                    day_totals[product.name] += product.quantity
                    global_totals[product.name] += product.quantity

            days.append(DaySummary(
                date=date,
                orders=day_orders,
                products=_to_sorted_counts(day_totals),
            ))

        products = _to_sorted_counts(global_totals)
        return ProductsSummaryModel(
            start=start,
            end=end,
            stats=SummaryStatsModel(
                orders=len(orders),
                items=sum(p.quantity for p in products),
                unique_products=len(products),
            ),
            products=products,
            days=days,
            report=_build_report(start, end, len(orders), products, days),
        )


def _to_sorted_counts(totals: dict[str, int]) -> list[ProductRowModel]:
    return sorted(
        [ProductRowModel(name=name, quantity=qty) for name, qty in totals.items()],
        key=lambda p: p.name,
    )


def _build_report(
    start: str,
    end: str,
    total_orders: int,
    products: list[ProductRowModel],
    days: list[DaySummary],
) -> str:
    """Relatório em texto usado no Copiar e no Salvar: o período, os totais de cada dia e os produtos de cada pedido.

    Fica no caso de uso porque o conteúdo e a ordem das seções são regra da operação (é o que a
    expedição usa para separar os itens), não um detalhe de tela.
    """
    header = (
        f"Entre {start} e {end} há {total_orders} pedido(s)\n"
        + _products_lines(products)
    )

    day_totals_section = ""
    order_details_section = ""

    for day in days:
        day_header = f"\n\n\n>> Dia {day.date} - {len(day.orders)} pedido(s)"
        day_totals_section += day_header + "\n" + _products_lines(day.products)

        order_details_section += day_header
        for order in day.orders:
            order_details_section += (
                f"\n\nPedido: {order.number} | {order.delivery_type} | {order.phone}\n"
                + _products_lines(order.products)
            )

    return header + _DIVIDER + day_totals_section + _DIVIDER + order_details_section


def _products_lines(products: list[ProductRowModel]) -> str:
    return "".join(f"{p.quantity:>4} -> {p.name}\n" for p in products)
