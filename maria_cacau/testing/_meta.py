"""Substituto de `requests.post` para a Conversions API da Meta."""

from typing import Any


class _FakeResponse:
    ok          = True
    status_code = 200

    def json(self) -> dict[str, Any]:
        return {"events_received": 1}


def fake_meta_post(url: str, **kwargs: Any) -> _FakeResponse:
    return _FakeResponse()
