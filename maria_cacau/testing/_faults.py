"""Falhas programadas da planilha falsa: a próxima leitura levanta a exceção dada, a mesma que o
cliente real levanta, e o tratamento de erro do app roda de verdade. Desligado por padrão."""

import threading

_lock = threading.Lock()
_pending: list[Exception] = []


def fail_next_read(error: Exception) -> None:
    with _lock:
        _pending.append(error)


def reset_faults() -> None:
    with _lock:
        _pending.clear()


def raise_pending() -> None:
    with _lock:
        error = _pending.pop(0) if _pending else None
    if error is not None:
        raise error
