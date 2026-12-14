"""`signature.is_signed`: só um manifesto assinado por uma chave do app é de confiança.

Cenários:
- manifesto gerado pela ferramenta da release é aceito, com acento e campos que o app não usa;
- qualquer campo trocado, incluído ou retirado depois da assinatura é recusado;
- assinatura ausente, ilegível, vazia ou de outra chave é recusada;
- vale qualquer chave da lista, e as do app são duas, distintas e de 32 bytes.

Fora deste arquivo: o conteúdo dos campos (repository).
"""

import base64

import pytest

from maria_cacau.features.updates.constants import PUBLIC_KEYS
from maria_cacau.features.updates.data import signature as signature_module
from maria_cacau.features.updates.data.signature import is_signed
from tests.support.signing import TEST_PUBLIC_KEY, signed

# Saída real da action `release-manifest`, com uma chave descartável: prova que os dois lados assinam
# e conferem os mesmos bytes.
_RELEASE_PUBLIC_KEY = 'iQKPeUrDc9Z03tWb01MgCVJcO9j95j5LSpDPJZ+ADdw='
_RELEASE_MANIFEST = {
    'version': '6.10.0',
    'channel': 'stable',
    'url': 'https://github.com/Maria-Cacau/Maria-Cacau-App/releases/download/6.10.0/Maria.Cacau.6.10.0.zip',
    'sha256': '4a70fe9aa6436e02c2dea340fbd1e352e4ef2d8ce6ca52ad25d4b95471fc8bf2',
    'size': 3,
    'published_at': '2026-12-13T12:00:00Z',
    'notes': 'Correção: ação e pão',
    'signature': 'Y9IcwnH+vFBQzD/GnUvTwE+f2qRDGNWYFfUJJ6Qly4wkeFRBE4kT2DeHNnTmgzHsNnLqacmwZRUKDqOeeBA3Dg==',
}


@pytest.fixture(autouse=True)
def _release_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(signature_module, 'PUBLIC_KEYS', (_RELEASE_PUBLIC_KEY,))


class TestIsSigned:
    def test_manifest_from_the_release_tool_is_accepted(self) -> None:
        """O que a CI publica passa na conferência do app."""
        # When / Then
        assert is_signed(_RELEASE_MANIFEST) is True

    @pytest.mark.parametrize(('field', 'value'), [
        ('version', '99.0.0'), ('url', 'https://evil.example/x.zip'), ('sha256', 'f' * 64), ('size', 4),
        ('channel', 'dev'), ('notes', 'Correcao: acao e pao'), ('published_at', '2027-01-01T00:00:00Z'),
        ('extra', 'campo novo'),
    ])
    def test_changed_field_breaks_the_signature(self, field: str, value: object) -> None:
        """Mexer em qualquer campo depois da assinatura invalida o manifesto."""
        # Given
        tampered = {**_RELEASE_MANIFEST, field: value}

        # When / Then
        assert is_signed(tampered) is False

    def test_removed_field_breaks_the_signature(self) -> None:
        """Tirar um campo também invalida."""
        # Given
        tampered = {key: value for key, value in _RELEASE_MANIFEST.items() if key != 'notes'}

        # When / Then
        assert is_signed(tampered) is False

    @pytest.mark.parametrize('signature', [None, '', 'não é base64', 7, base64.b64encode(bytes(64)).decode(), 'AAAA'])
    def test_unusable_signature_is_refused(self, signature: object) -> None:
        """Assinatura vazia, ilegível ou de tamanho errado é recusada sem derrubar a verificação."""
        # When / Then
        assert is_signed({**_RELEASE_MANIFEST, 'signature': signature}) is False

    def test_missing_signature_is_refused(self) -> None:
        """Sem o campo, não há como confiar."""
        # Given
        unsigned = {key: value for key, value in _RELEASE_MANIFEST.items() if key != 'signature'}

        # When / Then
        assert is_signed(unsigned) is False

    def test_signature_from_an_unknown_key_is_refused(self) -> None:
        """Assinado de verdade, mas por quem não é do app."""
        # When / Then
        assert is_signed(signed({'version': '6.10.0'})) is False

    @pytest.mark.parametrize('keys', [
        (_RELEASE_PUBLIC_KEY, TEST_PUBLIC_KEY), (TEST_PUBLIC_KEY, _RELEASE_PUBLIC_KEY),
    ])
    def test_any_key_of_the_list_is_enough(self, monkeypatch: pytest.MonkeyPatch, keys: tuple[str, str]) -> None:
        """A chave em uso ou a de reserva, em qualquer posição."""
        # Given
        monkeypatch.setattr(signature_module, 'PUBLIC_KEYS', keys)

        # When / Then
        assert is_signed(_RELEASE_MANIFEST) is True


class TestPublicKeys:
    def test_app_carries_two_distinct_keys(self) -> None:
        """Uma em uso e uma de reserva, cada uma com os 32 bytes de uma chave Ed25519."""
        # When
        sizes = [len(base64.b64decode(key, validate=True)) for key in PUBLIC_KEYS]

        # Then
        assert sizes == [32, 32]
        assert len(set(PUBLIC_KEYS)) == 2
