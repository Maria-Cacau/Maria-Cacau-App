"""`AuthUseCase`: a sessão acompanha o certificado.

Cenários:
- configurar com sucesso autentica a sessão; configurar com falha deixa a sessão como estava;
- limpar com certificado desautentica a sessão; limpar sem certificado não mexe nela.

Fora deste arquivo: o que é lido, enviado e guardado (repository).
"""

from pathlib import Path

import pytest

from maria_cacau.core import session
from maria_cacau.features.auth.domain.errors import InvalidCertificateFileError
from maria_cacau.features.auth.domain.use_case import AuthUseCase
from tests.mocks.settings import (BackendSpy, install_backend, service_account,
                                  write_bytes, write_json)


@pytest.fixture
def backend() -> BackendSpy:
    return install_backend()


class TestAuthUseCaseConfigure:
    def test_configure_authenticates_the_session(self, tmp_path: Path, backend: BackendSpy) -> None:
        """Certificado aceito: a sessão passa a autenticada."""
        # Given
        path = write_json(tmp_path, "c.json", service_account())

        # When
        AuthUseCase().configure(path)

        # Then
        assert session.is_authenticated is True

    def test_failed_configure_leaves_the_session_unauthenticated(
        self, tmp_path: Path, backend: BackendSpy,
    ) -> None:
        """Arquivo recusado não autentica."""
        # Given
        path = write_bytes(tmp_path, "c.json", b"nope")

        # When
        with pytest.raises(InvalidCertificateFileError):
            AuthUseCase().configure(path)

        # Then
        assert session.is_authenticated is False


class TestAuthUseCaseClear:
    def test_clear_unauthenticates_the_session(self, tmp_path: Path, backend: BackendSpy) -> None:
        """Com certificado removido, a sessão deixa de ser autenticada."""
        # Given
        use_case = AuthUseCase()
        use_case.configure(write_json(tmp_path, "c.json", service_account()))

        # When
        removed = use_case.clear()

        # Then
        assert removed is True
        assert session.is_authenticated is False

    def test_clear_without_certificate_keeps_the_session(self, backend: BackendSpy) -> None:
        """Nada removido: a sessão fica como estava."""
        # Given
        session.is_authenticated = True

        # When
        removed = AuthUseCase().clear()

        # Then
        assert removed is False
        assert session.is_authenticated is True
