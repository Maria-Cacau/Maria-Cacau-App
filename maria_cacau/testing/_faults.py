"""Falhas programadas da planilha falsa: a próxima leitura levanta a exceção dada, a mesma que o
cliente real levanta, e o tratamento de erro do app roda de verdade. Desligado por padrão.

Cada falha vale para uma leitura só, qualquer que seja a thread que a faça: telas que leem em
paralelo (a planilha serializa as leituras num lock) têm a falha em exatamente uma delas, e a
consulta termina com o erro depois de as duas acabarem."""

import threading

_lock = threading.Lock()
_pending: list[Exception] = []


def fail_next_read(error: Exception) -> None:
    with _lock:
        _pending.append(error)


def reset_faults() -> int:
    """Descarta as falhas que nenhuma leitura consumiu e devolve quantas eram."""
    with _lock:
        left = len(_pending)
        _pending.clear()
    return left


def raise_pending() -> None:
    with _lock:
        error = _pending.pop(0) if _pending else None
    if error is not None:
        raise error
