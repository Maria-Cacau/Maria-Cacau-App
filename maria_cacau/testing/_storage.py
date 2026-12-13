"""Estado inicial do ambiente de teste: app já autenticado e com uma planilha conectada."""

import json

from maria_cacau.core.environment import DATA_DIR
from maria_cacau.core.storage import CacheStorage, SecurityStorage, StorageKey

from .data import SHEET_ID, SHEET_NAME

_FAKE_SERVICE_ACCOUNT = {
    "type":         "service_account",
    "project_id":   "mc-test-mode",
    "client_email": "test-mode@mc-test-mode.example.com",
    "private_key":  "fake-test-mode-no-key-material",
}


def seed_storage() -> None:
    SecurityStorage().save(json.dumps(_FAKE_SERVICE_ACCOUNT), StorageKey.GOOGLE_CREDENTIALS)
    CacheStorage(DATA_DIR).save([{"nome": SHEET_NAME, "sheet_id": SHEET_ID}], StorageKey.SHEETS)
    CacheStorage(DATA_DIR).save(SHEET_ID, StorageKey.ACTIVE_SHEET)
