"""Configurações: a seção Ajuda.

Cenários:
- MCBDD-115: "Abrir documentação" abre a wiki no navegador;
- MCBDD-116: "Reportar problema" abre a página de solução de problemas no navegador.
"""

import pytest

from tests.support.screens.settings import SettingsScreen
from tests.support.system import Browser


class TestHelp:
    @pytest.mark.scenario("MCBDD-115")
    def test_open_documentation_opens_the_wiki(
        self, settings: SettingsScreen, browser: Browser
    ):
        # Given
        assert browser.opened == []

        # When
        settings.open_documentation()

        # Then
        assert browser.opened == ["https://github.com/Maria-Cacau/.github/wiki"]

    @pytest.mark.scenario("MCBDD-116")
    def test_report_problem_opens_the_troubleshooting_page(
        self, settings: SettingsScreen, browser: Browser
    ):
        # Given
        assert browser.opened == []

        # When
        settings.report_problem()

        # Then
        assert browser.opened == ["https://github.com/Maria-Cacau/.github/wiki/troubleshooting"]
