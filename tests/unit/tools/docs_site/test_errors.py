"""Scenarios of tools/docs_site/errors.py, with the real docs/erros.yml:

- Every error code of the app is on the page, or in the list of the ones that never reach the screen
- A code that left the app leaves the file too
- No code is explained twice
- The codes show as one, as many, as a prefix or not at all
- The search compares the message, the codes and what to do, without HTML
"""

import re
from pathlib import Path

import pytest

from tools.docs_site.errors import ErrorMessage, load_errors
from tools.docs_site.text import inline

_REPO = Path(__file__).parents[4]
_CODE = re.compile(r"""\bcode\s*=\s*["']([A-Z][A-Z_]*\d*)["']""")


@pytest.fixture(scope="module")
def errors():
    return load_errors(_REPO / "docs")


@pytest.fixture(scope="module")
def app_codes():
    return {
        code
        for path in (_REPO / "maria_cacau").rglob("*.py")
        for code in _CODE.findall(path.read_text(encoding="utf-8"))
    }


def _error(codes=(), prefix="", action="Tente de novo"):
    return ErrorMessage("Algo falhou.", codes, prefix, inline(action))


class TestCodes:
    def test_every_code_of_the_app_is_explained_or_off_screen(self, errors, app_codes):
        # When
        missing = app_codes - set(errors.codes) - set(errors.off_screen)
        # Then
        assert len(app_codes) > 30
        assert not missing, f"Add to docs/erros.yml: {sorted(missing)}"

    def test_a_code_that_left_the_app_leaves_the_file_too(self, errors, app_codes):
        # When
        gone = {*errors.codes, *errors.off_screen} - app_codes
        # Then
        assert not gone, f"Remove from docs/erros.yml: {sorted(gone)}"

    def test_no_code_is_explained_twice(self, errors):
        # Given
        codes = [*errors.codes, *errors.off_screen]
        # When / Then
        assert len(codes) == len(set(codes))


class TestErrorMessage:
    @pytest.mark.parametrize(
        ("error", "expected"),
        [
            (_error(codes=("DS11",)), "Código DS11"),
            (_error(codes=("AUTH002", "AUTH003")), "Códigos AUTH002, AUTH003"),
            (_error(prefix="HTTP"), "Código que começa com HTTP"),
            (_error(), ""),
        ],
        ids=["one", "many", "prefix", "none"],
    )
    def test_the_codes_show_as(self, error, expected):
        # When / Then
        assert error.code == expected

    def test_the_search_compares_everything_without_html(self):
        # Given
        error = _error(codes=("DS11",), action='Veja [a "ajuda"](x.html) & **tente**')
        # When / Then
        assert error.search.split() == [
            "Algo",
            "falhou.",
            "DS11",
            "Veja",
            "a",
            '"ajuda"',
            "&",
            "tente",
        ]
