"""Linha de comando do driver: argumentos, saída de texto e JSON, e o código de saída.

Cenários:
- `tree` imprime uma linha por elemento e `--json` imprime os dados;
- `click`, `set` e `press` imprimem `ok`, o valor que ficou, o aviso de ainda carregando e o diálogo aberto;
- erro do driver sai com código 1 numa linha `erro: ...` no stderr, sem traceback;
- `shot` manda o caminho absoluto, porque o app roda noutra pasta;
- a sessão do `--session` chega ao cliente; sem ele vale `default`;
- `status` de sessão morta é erro com instrução; `open` e `close` descrevem o que fizeram.
"""

import json
from pathlib import Path
from typing import Any

import pytest

from tools.driver import cli, lifecycle, session
from tools.driver.protocol import Command, DriverError


class Calls:
    def __init__(self) -> None:
        self.calls: list[tuple[Path, Command, dict[str, Any]]] = []
        self.answer: dict[str, Any] = {}
        self.error: DriverError | None = None

    def __call__(self, directory: Path, command: Command, patience: float, **arguments: Any) -> dict[str, Any]:
        self.calls.append((directory, command, arguments))
        if self.error:
            raise self.error
        return self.answer


@pytest.fixture
def calls(monkeypatch: pytest.MonkeyPatch) -> Calls:
    calls = Calls()
    monkeypatch.setattr(cli, "call", calls)
    return calls


class TestCli:
    def test_tree_prints_one_line_per_element(self, calls: Calls, capsys):
        # Given
        calls.answer = {"elements": [
            {"depth": 0, "kind": "button", "id": "a.b", "text": "Ok", "value": None, "flags": []},
            {"depth": 1, "kind": "input", "id": None, "text": None, "value": "", "flags": ["sem id"]},
        ]}

        # When
        code = cli.main(["tree"])

        # Then
        assert code == 0
        assert capsys.readouterr().out == 'button a.b "Ok"\n  input - = "" [sem id]\n'
        assert calls.calls[0][1:] == (Command.TREE, {"id": None})

    def test_json_prints_the_data(self, calls: Calls, capsys):
        # Given
        calls.answer = {"id": "a", "value": "x"}

        # When
        cli.main(["read", "a", "--json"])

        # Then
        assert json.loads(capsys.readouterr().out) == {"id": "a", "value": "x"}

    @pytest.mark.parametrize(
        ("answer", "text"),
        [
            ({"settled": True, "pending": 0, "dialog": None}, "ok"),
            ({"settled": True, "pending": 0, "dialog": None, "value": "07/12/2026"}, "ok · valor: 07/12/2026"),
            ({"settled": False, "pending": 2, "dialog": None}, "ok · ainda carregando (2 pedido(s) em andamento); use wait"),
            ({"settled": True, "pending": 0, "dialog": "Limpar"}, "ok · diálogo aberto: 'Limpar'"),
        ],
    )
    def test_action_output(self, calls: Calls, capsys, answer: dict, text: str):
        # Given
        calls.answer = answer

        # When
        code = cli.main(["click", "a.b"])

        # Then
        assert code == 0 and capsys.readouterr().out.strip() == text

    def test_set_and_press_send_their_arguments(self, calls: Calls):
        # Given
        calls.answer = {"settled": True, "pending": 0, "dialog": None}

        # When
        cli.main(["set", "a.b", "Maria", "--timeout", "3"])
        cli.main(["press", "a.b", "Enter"])

        # Then
        assert calls.calls[0][1:] == (Command.SET, {"id": "a.b", "value": "Maria", "timeout": 3.0})
        assert calls.calls[1][1:] == (Command.PRESS, {"id": "a.b", "key": "Enter", "timeout": 10.0})

    def test_error_exits_with_one_line_and_code_one(self, calls: Calls, capsys):
        # Given
        calls.error = DriverError("Não existe o identificador 'x'.")

        # When
        code = cli.main(["click", "x"])

        # Then
        captured = capsys.readouterr()
        assert code == 1 and captured.out == ""
        assert captured.err == "erro: Não existe o identificador 'x'.\n"

    def test_shot_sends_an_absolute_path(self, calls: Calls, capsys):
        # Given
        calls.answer = {"path": "/x/a.png", "size": [10, 20]}

        # When
        cli.main(["shot", "a.png", "--id", "a.b"])

        # Then
        sent = calls.calls[0][2]
        assert Path(sent["path"]).is_absolute() and sent["path"].endswith("a.png") and sent["id"] == "a.b"
        assert "10x20" in capsys.readouterr().out

    def test_session_option_selects_the_directory(self, calls: Calls):
        # Given
        calls.answer = {"settled": True, "pending": 0, "dialog": None}

        # When
        cli.main(["wait"])
        cli.main(["wait", "--session", "outra"])

        # Then
        assert calls.calls[0][0] == session.session_dir("default")
        assert calls.calls[1][0] == session.session_dir("outra")

    def test_status_of_a_dead_session_is_an_error(self, monkeypatch: pytest.MonkeyPatch, capsys):
        # Given
        monkeypatch.setattr(lifecycle, "state", lambda name: lifecycle.State(name, False))

        # When
        code = cli.main(["status"])

        # Then
        assert code == 1 and "tools.driver open" in capsys.readouterr().err

    def test_open_and_close_describe_what_they_did(self, monkeypatch: pytest.MonkeyPatch, capsys):
        # Given
        monkeypatch.setattr(
            lifecycle, "open_session", lambda name: lifecycle.State(name, True, 42, {"window": [1240, 800]})
        )
        monkeypatch.setattr(lifecycle, "close_session", lambda name: False)

        # When
        cli.main(["open"])
        cli.main(["close"])

        # Then
        assert capsys.readouterr().out.splitlines() == [
            "sessão default aberta · pid 42 · janela 1240x800", "sessão default não existia",
        ]
