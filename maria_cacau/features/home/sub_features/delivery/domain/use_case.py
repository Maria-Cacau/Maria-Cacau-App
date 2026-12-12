"""Caso de uso: busca e consolida entregas e pagamentos pendentes para uma data."""

from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

from maria_cacau.assets import strings

from ..data import OrdersRepository
from .models import (
    DeliveryModel,
    DeliveryStatsModel,
    DeliverySummaryModel,
    PendentRowModel,
    PendentTableRowModel,
)

_API_DATE_FORMAT = "%d/%m/%y"
_LABEL_DATE_FORMAT = "%d/%m"


class DeliveryUseCase:
    def __init__(self) -> None:
        self.repository = OrdersRepository()

    def get_summary(self, date: str) -> DeliverySummaryModel:
        orders = self._get_orders(date)
        return DeliverySummaryModel(
            date=date,
            date_label=datetime.strptime(date, _API_DATE_FORMAT).strftime(_LABEL_DATE_FORMAT),
            stats=DeliveryStatsModel(
                total=orders.deliveries.total,
                pendent=len(orders.pendent_orders),
                carriers=len(orders.deliveries.deliveries),
            ),
            pendent_rows=[_table_row(o) for o in orders.pendent_orders],
            report=_build_report(orders, date),
        )

    def _get_orders(self, date: str) -> DeliveryModel:
        """Busca deliveries e payments em paralelo e retorna o modelo consolidado."""
        with ThreadPoolExecutor(max_workers=2) as executor:
            future_deliveries = executor.submit(self.repository.get_deliveries, date)
            future_payments = executor.submit(self.repository.get_pendent_payments, date)

        return DeliveryModel(
            deliveries=future_deliveries.result(),
            pendent_orders=future_payments.result(),
        )


def _table_row(order: PendentRowModel) -> PendentTableRowModel:
    return PendentTableRowModel(
        number=order.number,
        name=order.name,
        carrier=order.delivery_type,
        phone=order.phone,
        amount=_currency(order.amount_pendent),
    )


def _currency(value: float) -> str:
    formatted = f"{value:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")
    return strings.DELIVERIES_CURRENCY.format(value=formatted)


def _build_report(model: DeliveryModel, date: str) -> str:
    """Relatório em texto usado no Copiar e no Salvar: entregas por transportadora e pagamentos pendentes do dia.

    Fica no caso de uso porque é a saída de negócio compartilhada pelas duas ações, não um detalhe de tela.
    """
    deliveries_lines = "\n".join(
        f"{d.type} = {d.count}" for d in model.deliveries.deliveries
    )
    report = f"Para o dia {date} temos: {model.deliveries.total} pedido(s)\n{deliveries_lines}\n\n"

    if not model.pendent_orders:
        report += "Sem nenhuma pendência!"
    else:
        pendent_lines = "\n".join(
            f"{o.number} -> {o.name} | {o.delivery_type} | {o.phone} | $: {o.amount_pendent}"
            for o in model.pendent_orders
        )
        report += f"Falta(m) pagar:\n{pendent_lines}"

    return report
