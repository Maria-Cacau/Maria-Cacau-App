from maria_cacau.backend.data_source.sheet_mapper import SheetTabs

from ._header import HEADER
from ._meta_orders import (META_ROWS, NUMBER_COMPLETE, NUMBER_EMAIL_ONLY,
                           NUMBER_EXPIRED, NUMBER_LAST_DAY, NUMBER_NO_CONTACT,
                           NUMBER_NO_PAYMENT_DATE, NUMBER_PHONE_ONLY,
                           NUMBER_SENT, NUMBER_ZERO_TOTAL, SENT_AT)
from ._orders import ROWS as _BASE_ROWS

SHEET_ID   = "planilha-de-teste"
SHEET_NAME = "Planilha de teste"
TAB        = SheetTabs.DATABASE
ROWS       = [*_BASE_ROWS, *META_ROWS]

__all__ = [
    'HEADER',
    'NUMBER_COMPLETE',
    'NUMBER_EMAIL_ONLY',
    'NUMBER_EXPIRED',
    'NUMBER_LAST_DAY',
    'NUMBER_NO_CONTACT',
    'NUMBER_NO_PAYMENT_DATE',
    'NUMBER_PHONE_ONLY',
    'NUMBER_SENT',
    'NUMBER_ZERO_TOTAL',
    'ROWS',
    'SENT_AT',
    'SHEET_ID',
    'SHEET_NAME',
    'TAB',
]
