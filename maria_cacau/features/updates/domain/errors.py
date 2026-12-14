"""Erros da feature de atualização."""


class UpdateError(Exception):
    """Falha ao verificar, baixar ou instalar uma atualização."""


class UpdateVerificationError(UpdateError):
    """O arquivo baixado não é o que o manifesto promete (tamanho, hash ou conteúdo do zip)."""


class UpdateCancelledError(UpdateError):
    """O download foi interrompido pelo usuário ou pelo fechamento do app."""
