from typing import Final

from PyQt6.QtCore import QObject, pyqtSignal


class UpdatesSignals(QObject):
    status_changed  = pyqtSignal(object)  # UpdateStatusModel
    found_on_launch = pyqtSignal(object)  # UpdateStatusModel — verificação de abertura achou AVAILABLE ou READY
    install_started = pyqtSignal()        # o instalador já está rodando: a tela fecha o app


signals: Final = UpdatesSignals()
