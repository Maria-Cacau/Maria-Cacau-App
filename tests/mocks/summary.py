"""Dublê do resumo de produtos: um resultado de consulta com o número de pedidos que o teste pedir."""

from maria_cacau.features.home.sub_features.summary.domain.models import (
    DayModel,
    OrderModel,
    ProductRowModel,
    ProductsSummaryModel,
    SummaryStatsModel,
)


def summary_model(orders: int, days: int = 2, report: str = "Relatório de teste") -> ProductsSummaryModel:
    """Mock: resumo com `orders` pedidos espalhados em `days` dias; `report` é o texto de copiar e salvar."""
    products = [ProductRowModel("Bolo", 2)]
    day_models = [DayModel(f"{10 + d}/12/2026", [], products) for d in range(days)]
    for index in range(orders):
        day_models[index % days].orders.append(
            OrderModel(f"{91000 + index},0", "11 90000-0001", "Motoboy", "10/12/2026", products)
        )
    return ProductsSummaryModel(
        start="10/12/2026", end="16/12/2026",
        stats=SummaryStatsModel(orders=orders, items=2 * orders, unique_products=1),
        products=products, days=day_models, report=report,
    )
