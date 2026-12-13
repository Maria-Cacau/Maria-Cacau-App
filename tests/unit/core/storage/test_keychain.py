"""`KeychainStorage`: segredos no cofre do sistema (no teste, um cofre em memória).

Cenários:
- salvar e ler devolve o mesmo texto; chave nunca salva lê nulo;
- apagar devolve verdadeiro se existia e falso se não;
- limpar tudo não apaga nada (o cofre não tem "apagar tudo");
- no ambiente de teste, o cofre usado é o em memória, nunca o do sistema.

Fora deste arquivo: a escolha entre cofre e arquivo (SecurityStorage) e os cofres reais de cada
sistema, que não rodam em teste.
"""

import keyring

from maria_cacau.core.storage._keychain import KeychainStorage
from maria_cacau.testing import memory_keyring


class TestKeychainStorage:
    def test_uses_the_in_memory_keyring_in_tests(self) -> None:
        """Construir o backend no teste liga o cofre em memória."""
        # When
        KeychainStorage()

        # Then
        assert keyring.get_keyring() is memory_keyring

    def test_roundtrip(self) -> None:
        """O texto lido é o salvo."""
        # Given
        storage = KeychainStorage()

        # When
        storage.save("segredo", "chave")

        # Then
        assert storage.retrieve("chave") == "segredo"

    def test_unknown_key_reads_none(self) -> None:
        """Chave nunca salva lê nulo."""
        # When / Then
        assert KeychainStorage().retrieve("nada") is None

    def test_delete_existing_key(self) -> None:
        """Apagar o que existe devolve verdadeiro e a chave passa a ler nulo."""
        # Given
        storage = KeychainStorage()
        storage.save("v", "chave")

        # When
        deleted = storage.delete("chave")

        # Then
        assert deleted is True
        assert storage.retrieve("chave") is None

    def test_delete_missing_key(self) -> None:
        """Apagar o que não existe devolve falso."""
        # When / Then
        assert KeychainStorage().delete("nada") is False

    def test_clean_all_keeps_the_secrets(self) -> None:
        """Limpar tudo não faz nada no cofre."""
        # Given
        storage = KeychainStorage()
        storage.save("v", "chave")

        # When
        storage.clean_all()

        # Then
        assert storage.retrieve("chave") == "v"
