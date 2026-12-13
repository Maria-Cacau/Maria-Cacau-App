"""`UpdateInstaller`: como o instalador do Windows é aberto.

Cenários:
- fora do Windows levanta `UpdateError` sem tentar rodar nada;
- no Windows monta o comando (instalador, opções silenciosas, log) e abre separado do app;
- se o job proíbe o breakaway, tenta de novo sem ele; falhando duas vezes levanta `UpdateError`.

Fora deste arquivo: quando abrir (use case) e extrair o arquivo (data source).
"""

from pathlib import Path
from types import SimpleNamespace

import pytest

from maria_cacau.features.updates.data import installer as installer_module
from maria_cacau.features.updates.data.installer import UpdateInstaller
from maria_cacau.features.updates.domain.errors import UpdateError


@pytest.fixture
def installer() -> UpdateInstaller:
    return UpdateInstaller()


class _Popen:
    def __init__(self, fail_times: int = 0) -> None:
        self.calls: list[tuple[list[str], dict]] = []
        self._fail_times = fail_times

    def __call__(self, command: list[str], **kwargs: object) -> None:
        self.calls.append((command, kwargs))
        if len(self.calls) <= self._fail_times:
            raise OSError('job proíbe breakaway')


def _fake_subprocess(popen: _Popen) -> SimpleNamespace:
    return SimpleNamespace(Popen=popen, DETACHED_PROCESS=8, CREATE_NEW_PROCESS_GROUP=512, CREATE_BREAKAWAY_FROM_JOB=16777216)



class TestUpdateInstallerLaunch:
    @pytest.mark.parametrize('platform', ['darwin', 'linux'])
    def test_outside_windows_raises_update_error(
        self, installer: UpdateInstaller, monkeypatch: pytest.MonkeyPatch, platform: str
    ) -> None:
        """Fora do Windows a instalação falha com `UpdateError`, sem tentar rodar nada."""
        # Given
        popen = _Popen()
        monkeypatch.setattr(installer_module, 'sys', SimpleNamespace(platform=platform))
        monkeypatch.setattr(installer_module, 'subprocess', _fake_subprocess(popen))

        # When / Then
        with pytest.raises(UpdateError):
            installer.launch(Path('setup.exe'))
        assert popen.calls == []

    def test_windows_runs_the_installer_detached(self, installer: UpdateInstaller, monkeypatch: pytest.MonkeyPatch) -> None:
        """No Windows o comando leva o instalador, as opções silenciosas e o log."""
        # Given
        popen = _Popen()
        monkeypatch.setattr(installer_module, 'sys', SimpleNamespace(platform='win32'))
        monkeypatch.setattr(installer_module, 'subprocess', _fake_subprocess(popen))

        # When
        installer.launch(Path('setup.exe'))

        # Then
        command, kwargs = popen.calls[0]
        assert command[:5] == ['setup.exe', '/VERYSILENT', '/SUPPRESSMSGBOXES', '/NORESTART', '/CLOSEAPPLICATIONS']
        assert command[5].startswith('/LOG=') and command[5].endswith('update-install.log')
        assert kwargs['creationflags'] == 8 | 512 | 16777216

    def test_retries_without_breakaway(self, installer: UpdateInstaller, monkeypatch: pytest.MonkeyPatch) -> None:
        """Se o job proíbe o breakaway, tenta de novo sem ele."""
        # Given
        popen = _Popen(fail_times=1)
        monkeypatch.setattr(installer_module, 'sys', SimpleNamespace(platform='win32'))
        monkeypatch.setattr(installer_module, 'subprocess', _fake_subprocess(popen))

        # When
        installer.launch(Path('setup.exe'))

        # Then
        assert [call[1]['creationflags'] for call in popen.calls] == [8 | 512 | 16777216, 8 | 512]

    def test_two_failures_raise_update_error(self, installer: UpdateInstaller, monkeypatch: pytest.MonkeyPatch) -> None:
        """Se as duas tentativas falham, o erro é de atualização."""
        # Given
        popen = _Popen(fail_times=2)
        monkeypatch.setattr(installer_module, 'sys', SimpleNamespace(platform='win32'))
        monkeypatch.setattr(installer_module, 'subprocess', _fake_subprocess(popen))

        # When / Then
        with pytest.raises(UpdateError):
            installer.launch(Path('setup.exe'))
        assert len(popen.calls) == 2
