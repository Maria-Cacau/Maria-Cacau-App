"""Scenarios of tools/docs_site/content.py, with the real docs/site.yml:

- Every page has a title and a summary
- The first steps and the features keep the order of the file
- The features have a picture with its real size
- A title can be different in the first steps
- The year and the company come from the pyproject.toml
"""

from pathlib import Path

import pytest
import yaml
from PIL import Image

from tools.docs_site.content import load

_REPO = Path(__file__).parents[4]


@pytest.fixture(scope="module")
def images(tmp_path_factory):
    """The pictures live in the wiki: blank ones stand in for them."""
    folder = tmp_path_factory.mktemp("images")
    data = yaml.safe_load((_REPO / "docs/site.yml").read_text(encoding="utf-8"))
    for page in data["paginas"].values():
        if "imagem" in page:
            Image.new("RGB", (1240, 800)).save(folder / page["imagem"])
    return folder


@pytest.fixture(scope="module")
def site(images):
    return load(_REPO / "docs", images, _REPO / "pyproject.toml")


class TestLoad:
    def test_every_page_has_a_title_and_a_summary(self, site):
        # When / Then
        assert all(page.title and page.summary for page in site.pages.values())

    def test_the_lists_keep_the_order_of_the_file(self, site):
        # When / Then
        assert [page.name for page in site.first_steps] == [
            "instalar",
            "certificado",
            "conectar",
        ]
        assert [page.name for page in site.features] == [
            "produtos",
            "entregas",
            "meta",
            "configuracoes",
        ]

    def test_the_features_have_a_picture_with_its_real_size(self, site):
        # When
        sizes = [(page.picture.width, page.picture.height) for page in site.features]
        # Then
        assert sizes == [(1240, 800)] * 4

    def test_a_title_can_be_different_in_the_first_steps(self, site):
        # Given
        install = site.pages["instalar"]
        # When / Then
        assert install.title == "Instalar e atualizar"
        assert install.step_title == "Instalar o app"
        assert site.pages["conectar"].step_title == site.pages["conectar"].title

    def test_the_year_and_the_company_come_from_the_project(self, images, tmp_path):
        # Given
        project = tmp_path / "pyproject.toml"
        project.write_text(
            '[tool.maria-cacau]\nyear = "2031"\ncompany = "Outra"\n', encoding="utf-8"
        )
        # When
        site = load(_REPO / "docs", images, project)
        # Then
        assert (site.year, site.company) == ("2031", "Outra")
