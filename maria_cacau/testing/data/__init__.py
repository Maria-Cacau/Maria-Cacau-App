from maria_cacau.backend.data_source.sheet_mapper import SheetTabs

from ._header import HEADER
from ._orders import ROWS

SHEET_ID   = "planilha-de-teste"
SHEET_NAME = "Planilha de teste"
TAB        = SheetTabs.DATABASE

__all__ = [
    'HEADER',
    'ROWS',
    'SHEET_ID',
    'SHEET_NAME',
    'TAB',
]
