"""Scenarios of code_problems, in tools/docs_site/check.py:

- Every code explained or off the screen: no problem
- A code of the app without explanation, one that left the app and one explained twice are problems
"""

import pytest

from tools.docs_site.check import code_problems
from tools.docs_site.errors import ErrorGroup, ErrorMessage, Errors
from tools.docs_site.text import inline


@pytest.fixture
def app(tmp_path):
    (tmp_path / "services").mkdir()
    (tmp_path / "services/sheet.py").write_text(
        "raise SheetError(code=\"DS11\")\nraise SheetError(code = 'DS12')\n",
        encoding="utf-8",
    )
    return tmp_path


def _errors(*codes, off_screen=()):
    message = ErrorMessage("Algo falhou.", codes, "", inline("Tente de novo"))
    return Errors(
        [ErrorGroup("Planilha", "", [message])], dict.fromkeys(off_screen, "")
    )


class TestCodeProblems:
    def test_explained_and_off_screen_codes_are_fine(self, app):
        # When / Then
        assert code_problems(_errors("DS11", off_screen=["DS12"]), app) == []

    @pytest.mark.parametrize(
        ("errors", "expected"),
        [
            (_errors("DS11"), "DS12: not in erros.yml"),
            (_errors("DS11", "DS12", "DS99"), "DS99: not in the app"),
            (_errors("DS11", "DS12", off_screen=["DS11"]), "DS11: explained twice"),
        ],
        ids=["missing", "gone", "twice"],
    )
    def test_the_problem_names_the_code(self, app, errors, expected):
        # When / Then
        assert code_problems(errors, app) == [expected]
