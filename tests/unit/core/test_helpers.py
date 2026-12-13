"""`core/helpers.py`: formatadores brasileiros e gravação do texto escolhido pelo usuário.

Cenários:
- inteiro com ponto de milhar, nos limites de 3 e 4 dígitos, zero e negativo;
- valor em reais com duas casas, milhar com ponto e centavos com vírgula;
- texto salvo em UTF-8 no destino escolhido, destino cancelado, erro de escrita propagado;
- título, nome sugerido e filtro repassados ao diálogo.

Fora deste arquivo: o fluxo de copiar/salvar das telas (`shared/report.py`).
"""

from pathlib import Path

import pytest
from PyQt6.QtWidgets import QFileDialog

from maria_cacau.core.helpers import format_brl, format_int, save_text_file
from tests.support.system import SaveDialog


class TestFormatInt:
    @pytest.mark.parametrize(("value", "expected"), [
        (0, "0"), (7, "7"), (999, "999"), (1000, "1.000"),
        (6995, "6.995"), (1234567, "1.234.567"), (-1234, "-1.234"),
    ])
    def test_thousands_separator(self, value: int, expected: str) -> None:
        """Ponto a cada três dígitos, só quando há mais de três."""
        # Given
        number = value

        # When
        label = format_int(number)

        # Then
        assert label == expected


class TestFormatBrl:
    @pytest.mark.parametrize(("value", "expected"), [
        (0, "R$ 0,00"), (0.99, "R$ 0,99"), (5, "R$ 5,00"), (1234.5, "R$ 1.234,50"),
        (1234567.891, "R$ 1.234.567,89"), (-10.5, "R$ -10,50"),
    ])
    def test_brazilian_currency(self, value: float, expected: str) -> None:
        """Duas casas, vírgula nos centavos e ponto no milhar."""
        # Given
        amount = value

        # When
        label = format_brl(amount)

        # Then
        assert label == expected


class TestSaveTextFile:
    def test_writes_utf8_to_the_chosen_path(self, qapp, save_dialog: SaveDialog, tmp_path: Path) -> None:
        """O texto com acento vai inteiro para o arquivo escolhido e devolve True."""
        # Given
        target = tmp_path / "resumo.txt"
        save_dialog.choose(target)

        # When
        saved = save_text_file(None, "Salvar", "resumo.txt", "Texto (*.txt)", "Sem nenhuma pendência!")

        # Then
        assert saved is True
        assert target.read_bytes() == "Sem nenhuma pendência!".encode()

    def test_cancelled_dialog_writes_nothing(self, qapp, save_dialog: SaveDialog, tmp_path: Path) -> None:
        """Sem destino escolhido nada é gravado e devolve False."""
        # Given
        save_dialog.cancel()

        # When
        saved = save_text_file(None, "Salvar", "resumo.txt", "Texto (*.txt)", "conteúdo")

        # Then
        assert saved is False
        assert list(tmp_path.iterdir()) == []

    def test_write_error_is_propagated(self, qapp, save_dialog: SaveDialog, tmp_path: Path) -> None:
        """Pasta que não existe: o erro de escrita chega a quem chamou."""
        # Given
        save_dialog.choose(tmp_path / "nao-existe" / "resumo.txt")

        # When
        with pytest.raises(OSError):
            save_text_file(None, "Salvar", "resumo.txt", "Texto (*.txt)", "conteúdo")

        # Then
        assert list(tmp_path.iterdir()) == []

    def test_dialog_receives_title_default_name_and_filter(
        self, qapp, monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        """O diálogo abre com o pai, o título, o nome sugerido e o filtro dados."""
        # Given
        received: list[tuple] = []

        def fake_dialog(*args: object) -> tuple[str, str]:
            received.append(args)
            return "", ""

        monkeypatch.setattr(QFileDialog, "getSaveFileName", fake_dialog)

        # When
        save_text_file(None, "Titulo X", "nome-y.txt", "Filtro Z", "c")

        # Then
        assert received == [(None, "Titulo X", "nome-y.txt", "Filtro Z")]
