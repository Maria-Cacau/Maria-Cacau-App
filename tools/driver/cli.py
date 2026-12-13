"""Linha de comando do driver: `python -m tools.driver <comando>`."""

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from . import lifecycle, session
from .client import call
from .element import Element
from .protocol import Command, DriverError
from .waiting import DEFAULT_TIMEOUT


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="python -m tools.driver", description="Manuseia o app Maria Cacau em dev, como um usuário.")
    commands = parser.add_subparsers(dest="command", required=True)

    def add(name: str, help_text: str, *arguments: tuple[str, dict], timeout: bool = False, as_json: bool = True):
        sub = commands.add_parser(name, help=help_text)
        sub.add_argument("--session", default=session.DEFAULT_NAME, help="nome da sessão (padrão: default)")
        for flag, options in arguments:
            sub.add_argument(flag, **options)
        if timeout:
            sub.add_argument("--timeout", type=float, default=DEFAULT_TIMEOUT, help="segundos de espera pelo app assentar")
        if as_json:
            sub.add_argument("--json", action="store_true", help="saída em JSON")
        return sub

    add("open", "sobe o app isolado, com dados fictícios, e volta quando ele iniciou")
    add("tree", "o que está visível agora", ("id", {"nargs": "?", "help": "só este elemento e o que está dentro dele"}))
    add("click", "clica num elemento", ("id", {}), timeout=True)
    add("set", "digita um valor (texto, ou data dd/mm/aaaa)", ("id", {}), ("value", {}), timeout=True)
    add("press", "aperta uma tecla (Enter, Escape, Tab, Ctrl+A...)", ("id", {}), ("key", {}), timeout=True)
    add("read", "lê o valor completo (tabela, texto, data)", ("id", {}))
    add("shot", "salva um print da janela, ou de um elemento", ("file", {}), ("--id", {"help": "só este elemento"}), as_json=True)
    add("wait", "espera o app assentar", timeout=True)
    add("status", "estado da sessão")
    add("close", "encerra o app e limpa a sessão", as_json=False)
    return parser


def _directory(name: str) -> Path:
    return session.session_dir(name)


def _tree_lines(data: dict[str, Any]) -> list[str]:
    return [Element(**element).line() for element in data["elements"]]


def _action_text(data: dict[str, Any]) -> str:
    parts = ["ok"]
    if data.get("value"):
        parts.append(f"valor: {data['value']}")
    if not data.get("settled", True):
        parts.append(f"ainda carregando ({data['pending']} pedido(s) em andamento); use wait")
    if data.get("dialog"):
        parts.append(f"diálogo aberto: {data['dialog']!r}")
    return " · ".join(parts)


def _status_text(name: str, state: lifecycle.State) -> str:
    data = state.data or {}
    window = "x".join(map(str, data.get("window", [])))
    return (
        f"sessão {name}: aberta · pid {state.pid} · janela {window} · "
        f"pedidos {data.get('pending', '?')} · diálogo {data.get('dialog') or '-'} · {data.get('uptime', '?')}s"
    )


def run(arguments: argparse.Namespace) -> tuple[str, Any]:
    """Executa o comando e devolve o texto para o terminal e os dados para `--json`."""
    name, command = arguments.session, arguments.command
    if command == "open":
        state = lifecycle.open_session(name)
        return f"sessão {name} aberta · pid {state.pid} · janela {'x'.join(map(str, state.data['window']))}", state.data
    if command == "close":
        closed = lifecycle.close_session(name)
        return (f"sessão {name} fechada" if closed else f"sessão {name} não existia"), {"closed": closed}
    if command == "status":
        state = lifecycle.state(name)
        if not state.alive:
            raise DriverError(f"A sessão {name!r} não está aberta (app encerrado ou nunca aberto). Abra com: python -m tools.driver open --session {name}")
        return _status_text(name, state), state.data

    directory = _directory(name)
    timeout = getattr(arguments, "timeout", DEFAULT_TIMEOUT)
    match command:
        case "tree":
            data = call(directory, Command.TREE, timeout, id=arguments.id)
            return "\n".join(_tree_lines(data)), data
        case "read":
            data = call(directory, Command.READ, timeout, id=arguments.id)
            return data["value"], data
        case "shot":
            data = call(directory, Command.SHOT, timeout, path=str(Path(arguments.file).resolve()), id=arguments.id)
            return f"ok · {data['path']} · {data['size'][0]}x{data['size'][1]}", data
        case "click":
            data = call(directory, Command.CLICK, timeout + 5, id=arguments.id, timeout=timeout)
        case "set":
            data = call(directory, Command.SET, timeout + 5, id=arguments.id, value=arguments.value, timeout=timeout)
        case "press":
            data = call(directory, Command.PRESS, timeout + 5, id=arguments.id, key=arguments.key, timeout=timeout)
        case _:
            data = call(directory, Command.WAIT, timeout + 5, timeout=timeout)
    return _action_text(data), data


def main(argv: Sequence[str] | None = None) -> int:
    arguments = _parser().parse_args(argv)
    try:
        text, data = run(arguments)
    except DriverError as error:
        print(f"erro: {error}", file=sys.stderr)
        return 1
    print(json.dumps(data, ensure_ascii=False) if getattr(arguments, "json", False) else text)
    return 0
