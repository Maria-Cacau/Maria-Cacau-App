"""Origem dos dados do app no driver: único ponto que decide de onde eles vêm.

Hoje só existem os dados fictícios do ambiente de teste."""

from collections.abc import Mapping

_ENVIRONMENT = {"MC_ENVIRONMENT": "test"}


def environment() -> dict[str, str]:
    """Variáveis de ambiente que escolhem a origem dos dados."""
    return dict(_ENVIRONMENT)


def violations(environ: Mapping[str, str]) -> list[str]:
    """O que, no ambiente do processo, não corresponde à origem dos dados escolhida."""
    return [
        f"{name} deve ser {value!r}"
        for name, value in _ENVIRONMENT.items()
        if environ.get(name) != value
    ]


def prepare_data() -> None:
    """Completa os dados fictícios que o app não semeia sozinho ao abrir: as credenciais da Meta."""
    from maria_cacau.testing import seed_meta_credentials

    seed_meta_credentials()
