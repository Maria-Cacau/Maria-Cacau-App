"""O app só conhece o handler e a seção de Configurações; o resto é interno da feature."""

from .presentation import UpdatesHandler, UpdatesSectionController

__all__ = ["UpdatesHandler", "UpdatesSectionController"]
