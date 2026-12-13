"""`UpdatesRepository`: manifesto, download, arquivo pronto, extração e instalador.

Cenários:
- manifesto: aceita só asset das releases oficiais, sha256 de 64 hex (maiúsculo vira minúsculo),
  tamanho inteiro positivo (nem zero, nem negativo, nem booleano), versão `N(.N)*`; erro HTTP sobe;
- download: hash ou tamanho errado (a menos, a mais) nunca deixa o zip nem o `.part`; cancelar apaga o
  `.part`; uma exceção de fora do esperado também; sucesso grava zip e metadados, e relê como pronto;
  progresso entregue em bytes acumulados; um download novo apaga o anterior;
- `read_ready`: sem zip ou com metadados quebrados/recusados não há arquivo pronto;
- `verify`: reconfere o hash do arquivo em disco, e recusa arquivo ausente;
- `extract_installer`: zip com um `.exe` grava `setup.exe`; zero ou mais de um é recusado; o nome do
  membro (`../`, caminho absoluto) não decide o destino; zip corrompido é recusado;
- `launch_installer`: fora do Windows levanta `UpdateError`; no Windows monta o comando e tenta de
  novo sem breakaway; falhando duas vezes levanta `UpdateError`;
- última verificação: grava e lê o instante; valor corrompido vira nulo.

Fora deste arquivo: a decisão de oferecer ou não a versão (use case) e os eventos de log.
"""

import io
import json
import zipfile
from datetime import UTC, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest
import requests

from maria_cacau.features.updates.data import repository as repository_module
from maria_cacau.features.updates.data.repository import UpdatesRepository
from maria_cacau.features.updates.domain.errors import (UpdateCancelledError, UpdateError,
                                                         UpdateVerificationError)
from maria_cacau.features.updates.domain.models import ReleaseModel
from tests.mocks.updates import (ASSET_URL, MANIFEST_URL, FakeResponse, FakeServer,
                                 manifest_of, release_for)

_PAYLOAD = b'0123456789' * 20
_SHA = 'ab' * 32


@pytest.fixture
def server(monkeypatch: pytest.MonkeyPatch) -> FakeServer:
    fake = FakeServer()
    monkeypatch.setattr(repository_module.requests, 'get', fake.get)
    return fake


@pytest.fixture
def repo() -> UpdatesRepository:
    return UpdatesRepository()


def _zip_of(members: dict[str, bytes]) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, 'w') as archive:
        for name, content in members.items():
            archive.writestr(name, content)
    return buffer.getvalue()


def _install_zip(repo: UpdatesRepository, server: FakeServer, members: dict[str, bytes]) -> ReleaseModel:
    payload = _zip_of(members)
    release = release_for(payload)
    server.serve_file(release, [payload])
    repo.download(release, lambda _r: None, lambda: False)
    return release


def _manifest(**overrides: object) -> dict:
    data = {'version': '6.10.0', 'url': ASSET_URL, 'sha256': _SHA, 'size': 100}
    data.update(overrides)
    return data


class TestUpdatesRepositoryFetchLatest:
    def test_valid_manifest_becomes_a_release(self, repo: UpdatesRepository, server: FakeServer) -> None:
        """Manifesto completo vira o release, com o hash em minúsculas."""
        # Given
        server.routes[MANIFEST_URL] = FakeResponse(json_body=_manifest(sha256='AB' * 32))

        # When
        release = repo.fetch_latest()

        # Then
        assert release == ReleaseModel('6.10.0', ASSET_URL, _SHA, 100)

    @pytest.mark.parametrize('url', [
        'https://evil.example/Maria-Cacau/Maria-Cacau-App/releases/download/v6.10.0/setup.zip',
        'http://github.com/Maria-Cacau/Maria-Cacau-App/releases/download/v6.10.0/setup.zip',
        'https://github.com/Maria-Cacau/Maria-Cacau-App/releases/latest/download/setup.zip',
        'https://github.com/Maria-Cacau/Maria-Cacau-App/releases/downloadx/v6.10.0/setup.zip',
        'https://github.com/Maria-Cacau/Other-App/releases/download/v6.10.0/setup.zip',
        'https://github.com.evil.example/Maria-Cacau/Maria-Cacau-App/releases/download/v1/setup.zip',
        'https://evil.example/?u=https://github.com/Maria-Cacau/Maria-Cacau-App/releases/download/x',
        'https://evil.example/https://github.com/Maria-Cacau/Maria-Cacau-App/releases/download/v6.10.0/setup.zip',
        ' https://github.com/Maria-Cacau/Maria-Cacau-App/releases/download/v6.10.0/setup.zip',
        '',
    ])
    def test_asset_outside_the_official_releases_is_refused(
        self, repo: UpdatesRepository, server: FakeServer, url: str
    ) -> None:
        """O endereço do arquivo só pode ser de um asset das releases oficiais."""
        # Given
        server.routes[MANIFEST_URL] = FakeResponse(json_body=_manifest(url=url))

        # When / Then
        with pytest.raises(UpdateError):
            repo.fetch_latest()

    @pytest.mark.parametrize('sha', ['', 'a' * 63, 'a' * 65, 'ab' * 31, 'ab' * 33, 'zz' * 32, ('ab' * 32) + '\n', ' ' + 'ab' * 31 + 'a'])
    def test_sha256_must_be_sixty_four_hex_digits(
        self, repo: UpdatesRepository, server: FakeServer, sha: str
    ) -> None:
        """Hash curto, longo, com letra fora de hex ou com sobra é recusado."""
        # Given
        server.routes[MANIFEST_URL] = FakeResponse(json_body=_manifest(sha256=sha))

        # When / Then
        with pytest.raises(UpdateError):
            repo.fetch_latest()

    @pytest.mark.parametrize('size', [0, -1, -4096, True, False, 12.5, '100', None])
    def test_size_must_be_a_positive_integer(
        self, repo: UpdatesRepository, server: FakeServer, size: object
    ) -> None:
        """Tamanho zero, negativo, booleano, decimal ou texto é recusado."""
        # Given
        server.routes[MANIFEST_URL] = FakeResponse(json_body=_manifest(size=size))

        # When / Then
        with pytest.raises(UpdateError):
            repo.fetch_latest()

    def test_size_one_is_accepted(self, repo: UpdatesRepository, server: FakeServer) -> None:
        """O menor tamanho positivo passa."""
        # Given
        server.routes[MANIFEST_URL] = FakeResponse(json_body=_manifest(size=1))

        # When
        release = repo.fetch_latest()

        # Then
        assert release.size == 1

    @pytest.mark.parametrize('version', ['v6.10.0', '6.10.0-beta', '', 'latest'])
    def test_invalid_version_is_refused(self, repo: UpdatesRepository, server: FakeServer, version: str) -> None:
        """Versão fora de `N(.N)*` não entra."""
        # Given
        server.routes[MANIFEST_URL] = FakeResponse(json_body=_manifest(version=version))

        # When / Then
        with pytest.raises(UpdateError):
            repo.fetch_latest()

    @pytest.mark.parametrize('field', ['version', 'url', 'sha256', 'size'])
    def test_missing_field_is_refused(self, repo: UpdatesRepository, server: FakeServer, field: str) -> None:
        """Faltando qualquer campo o manifesto é recusado."""
        # Given
        body = _manifest()
        del body[field]
        server.routes[MANIFEST_URL] = FakeResponse(json_body=body)

        # When / Then
        with pytest.raises(UpdateError):
            repo.fetch_latest()

    @pytest.mark.parametrize('body', [[], 'texto', None, 7])
    def test_manifest_that_is_not_an_object_is_refused(
        self, repo: UpdatesRepository, server: FakeServer, body: object
    ) -> None:
        """JSON que não é objeto não é manifesto."""
        # Given
        server.routes[MANIFEST_URL] = FakeResponse(json_body=body)

        # When / Then
        with pytest.raises(UpdateError):
            repo.fetch_latest()

    def test_manifest_request_has_a_timeout(self, repo: UpdatesRepository, server: FakeServer) -> None:
        """A consulta ao manifesto nunca fica pendurada: conexão 10 s, leitura 15 s."""
        # Given
        server.routes[MANIFEST_URL] = FakeResponse(json_body=_manifest())

        # When
        repo.fetch_latest()

        # Then
        assert server.kwargs == [{'timeout': (10, 15)}]

    def test_http_error_propagates(self, repo: UpdatesRepository, server: FakeServer) -> None:
        """Resposta 404 ou 500 não vira release."""
        # Given
        server.routes[MANIFEST_URL] = FakeResponse(json_body=_manifest(), status=404)

        # When / Then
        with pytest.raises(requests.HTTPError):
            repo.fetch_latest()


class TestUpdatesRepositoryDownload:
    def test_success_saves_the_zip_and_the_metadata(self, repo: UpdatesRepository, server: FakeServer) -> None:
        """Baixado e conferido: zip no lugar, sem `.part`, e o arquivo vale como pronto."""
        # Given
        release = release_for(_PAYLOAD)
        server.serve_file(release, [_PAYLOAD[:70], _PAYLOAD[70:]])

        # When
        repo.download(release, lambda _r: None, lambda: False)

        # Then
        assert repo._zip.read_bytes() == _PAYLOAD
        assert not repo._part.exists()
        assert repo.read_ready() == release
        assert json.loads(repo._meta.read_text(encoding='utf-8')) == manifest_of(release)

    def test_request_streams_with_a_timeout(self, repo: UpdatesRepository, server: FakeServer) -> None:
        """O arquivo vem em fluxo, sem carregar tudo na memória, e com limite de espera."""
        # Given
        release = release_for(_PAYLOAD)
        server.serve_file(release, [_PAYLOAD])

        # When
        repo.download(release, lambda _r: None, lambda: False)

        # Then
        assert server.urls == [release.url]
        assert server.kwargs == [{'stream': True, 'timeout': (10, 30)}]

    def test_progress_reports_accumulated_bytes(self, repo: UpdatesRepository, server: FakeServer) -> None:
        """Cada pedaço informa o total recebido até ali."""
        # Given
        release = release_for(_PAYLOAD)
        server.serve_file(release, [_PAYLOAD[:50], _PAYLOAD[50:120], _PAYLOAD[120:]])
        seen: list[int] = []

        # When
        repo.download(release, seen.append, lambda: False)

        # Then
        assert seen == [50, 120, 200]

    def test_wrong_hash_leaves_nothing_behind(self, repo: UpdatesRepository, server: FakeServer) -> None:
        """Mesmo tamanho, outro conteúdo: recusado, sem zip e sem `.part`."""
        # Given
        release = release_for(_PAYLOAD)
        server.serve_file(release, [b'x' * len(_PAYLOAD)])

        # When / Then
        with pytest.raises(UpdateVerificationError, match='hash'):
            repo.download(release, lambda _r: None, lambda: False)
        assert not repo._zip.exists()
        assert not repo._part.exists()
        assert repo.read_ready() is None

    @pytest.mark.parametrize('delta', [-1, -100])
    def test_fewer_bytes_than_promised_leaves_nothing_behind(
        self, repo: UpdatesRepository, server: FakeServer, delta: int
    ) -> None:
        """Arquivo incompleto é recusado, sem zip e sem `.part`."""
        # Given
        release = release_for(_PAYLOAD)
        server.serve_file(release, [_PAYLOAD[:len(_PAYLOAD) + delta]])

        # When / Then
        with pytest.raises(UpdateVerificationError, match='incompleto'):
            repo.download(release, lambda _r: None, lambda: False)
        assert not repo._zip.exists()
        assert not repo._part.exists()

    @pytest.mark.parametrize('extra', [1, 100])
    def test_more_bytes_than_promised_leaves_nothing_behind(
        self, repo: UpdatesRepository, server: FakeServer, extra: int
    ) -> None:
        """Arquivo maior que o prometido é interrompido e não deixa nada."""
        # Given
        release = release_for(_PAYLOAD)
        server.serve_file(release, [_PAYLOAD, b'x' * extra])

        # When / Then
        with pytest.raises(UpdateVerificationError, match='maior'):
            repo.download(release, lambda _r: None, lambda: False)
        assert not repo._zip.exists()
        assert not repo._part.exists()

    def test_cancel_deletes_the_part_file(self, repo: UpdatesRepository, server: FakeServer) -> None:
        """Cancelar no meio apaga o `.part` e não deixa zip."""
        # Given
        release = release_for(_PAYLOAD)
        server.serve_file(release, [_PAYLOAD[:100], _PAYLOAD[100:]])
        answers = iter([False, True])

        # When / Then
        with pytest.raises(UpdateCancelledError):
            repo.download(release, lambda _r: None, lambda: next(answers))
        assert not repo._part.exists()
        assert not repo._zip.exists()

    def test_unexpected_error_deletes_the_part_file(self, repo: UpdatesRepository, server: FakeServer) -> None:
        """Erro que o fluxo não trata também apaga o `.part`."""
        # Given
        release = release_for(_PAYLOAD)
        server.serve_file(release, [_PAYLOAD[:100], _PAYLOAD[100:]])

        def explode(_received: int) -> None:
            raise KeyboardInterrupt

        # When / Then
        with pytest.raises(KeyboardInterrupt):
            repo.download(release, explode, lambda: False)
        assert not repo._part.exists()

    def test_http_error_leaves_nothing(self, repo: UpdatesRepository, server: FakeServer) -> None:
        """Resposta de erro não deixa arquivo."""
        # Given
        release = release_for(_PAYLOAD)
        server.serve_file(release, [], status=500)

        # When / Then
        with pytest.raises(requests.HTTPError):
            repo.download(release, lambda _r: None, lambda: False)
        assert not repo._part.exists()
        assert repo.read_ready() is None

    def test_a_failed_download_deletes_the_previous_file(self, repo: UpdatesRepository, server: FakeServer) -> None:
        """Começar outro download descarta o arquivo pronto anterior: ele não fica de pé se o novo falha."""
        # Given
        old = _install_zip(repo, server, {'setup.exe': b'old'})
        new = release_for(_PAYLOAD, '6.11.0', ASSET_URL.replace('v6.10.0', 'v6.11.0'))
        server.serve_file(new, [b'x' * len(_PAYLOAD)])

        # When / Then
        with pytest.raises(UpdateVerificationError):
            repo.download(new, lambda _r: None, lambda: False)
        assert old.version == '6.10.0'
        assert repo.read_ready() is None


class TestUpdatesRepositoryReadReady:
    def test_without_zip_is_none(self, repo: UpdatesRepository) -> None:
        """Só os metadados, sem o zip, não é arquivo pronto."""
        # Given
        repo._dir.mkdir(parents=True, exist_ok=True)
        repo._meta.write_text(json.dumps(_manifest()), encoding='utf-8')

        # When
        ready = repo.read_ready()

        # Then
        assert ready is None

    @pytest.mark.parametrize('meta', [
        None,
        '',
        '{quebrado',
        '[]',
        json.dumps({'version': '6.10.0'}),
        json.dumps(_manifest(url='https://evil.example/setup.zip')),
        json.dumps(_manifest(sha256='nope')),
        json.dumps(_manifest(size=0)),
    ])
    def test_zip_with_missing_or_refused_metadata_is_none(self, repo: UpdatesRepository, meta: str | None) -> None:
        """Metadados ausentes, ilegíveis ou recusados pelo mesmo crivo do manifesto."""
        # Given
        repo._dir.mkdir(parents=True, exist_ok=True)
        repo._zip.write_bytes(_PAYLOAD)
        if meta is not None:
            repo._meta.write_text(meta, encoding='utf-8')

        # When
        ready = repo.read_ready()

        # Then
        assert ready is None


class TestUpdatesRepositoryVerify:
    def test_intact_file_passes(self, repo: UpdatesRepository, server: FakeServer) -> None:
        """Arquivo igual ao do hash prometido passa."""
        # Given
        payload = _zip_of({'setup.exe': b'a'})
        release = _install_zip(repo, server, {'setup.exe': b'a'})

        # When / Then
        repo.verify(release)
        assert repo._zip.read_bytes() == payload

    def test_file_changed_after_download_is_refused(self, repo: UpdatesRepository, server: FakeServer) -> None:
        """Um byte trocado em disco depois do download reprova na conferência."""
        # Given
        release = _install_zip(repo, server, {'setup.exe': b'a'})
        content = bytearray(repo._zip.read_bytes())
        content[-1] ^= 0xFF
        repo._zip.write_bytes(bytes(content))

        # When / Then
        with pytest.raises(UpdateVerificationError):
            repo.verify(release)

    def test_other_release_hash_is_refused(self, repo: UpdatesRepository, server: FakeServer) -> None:
        """O hash esperado vem do release recebido, não do arquivo."""
        # Given
        release = _install_zip(repo, server, {'setup.exe': b'a'})
        other = ReleaseModel(release.version, release.url, _SHA, release.size)

        # When / Then
        with pytest.raises(UpdateVerificationError):
            repo.verify(other)

    def test_missing_file_is_refused(self, repo: UpdatesRepository) -> None:
        """Sem arquivo não há o que instalar."""
        # When / Then
        with pytest.raises(UpdateVerificationError):
            repo.verify(release_for(_PAYLOAD))


class TestUpdatesRepositoryExtractInstaller:
    def test_single_exe_is_written_as_setup_exe(self, repo: UpdatesRepository, server: FakeServer) -> None:
        """O único `.exe` do zip vira `setup.exe`, mesmo com outros arquivos ao lado."""
        # Given
        _install_zip(repo, server, {'Instalador-6.10.0.EXE': b'MZ-real', 'LEIAME.txt': b'oi'})

        # When
        path = repo.extract_installer()

        # Then
        assert path == repo._dir / 'setup.exe'
        assert path.read_bytes() == b'MZ-real'

    @pytest.mark.parametrize('members', [
        {'LEIAME.txt': b'oi'},
        {},
        {'a.exe': b'1', 'b.exe': b'2'},
        {'a.exe': b'1', 'sub/b.exe': b'2', 'LEIAME.txt': b'oi'},
        {'pasta.exe/': b''},
    ])
    def test_zero_or_many_executables_are_refused(
        self, repo: UpdatesRepository, server: FakeServer, members: dict[str, bytes]
    ) -> None:
        """Só um instalador por zip: nenhum ou vários são recusados e nada é extraído."""
        # Given
        _install_zip(repo, server, members)

        # When / Then
        with pytest.raises(UpdateVerificationError):
            repo.extract_installer()
        assert not repo._setup.exists()

    def test_directory_entry_named_like_an_exe_is_ignored(self, repo: UpdatesRepository, server: FakeServer) -> None:
        """Pasta `x.exe/` no zip não conta como instalador."""
        # Given
        _install_zip(repo, server, {'pasta.exe/': b'', 'Setup.exe': b'MZ-real'})

        # When
        path = repo.extract_installer()

        # Then
        assert path.read_bytes() == b'MZ-real'

    @pytest.mark.parametrize('name', ['../evil.exe', '/tmp/evil.exe', 'a/../../evil.exe', 'C:\\evil.exe'])
    def test_member_name_never_decides_the_destination(
        self, repo: UpdatesRepository, server: FakeServer, tmp_path: Path, name: str
    ) -> None:
        """Nome com `..` ou caminho absoluto é gravado do mesmo jeito em `setup.exe`."""
        # Given
        _install_zip(repo, server, {name: b'MZ'})

        # When
        path = repo.extract_installer()

        # Then
        assert path == repo._dir / 'setup.exe'
        assert path.read_bytes() == b'MZ'
        assert sorted(p.name for p in repo._dir.parent.iterdir() if p.name.endswith('evil.exe')) == []

    def test_corrupt_zip_is_refused(self, repo: UpdatesRepository) -> None:
        """Arquivo que não é zip vira erro de verificação."""
        # Given
        repo._dir.mkdir(parents=True, exist_ok=True)
        repo._zip.write_bytes(b'isto nao e um zip')

        # When / Then
        with pytest.raises(UpdateVerificationError):
            repo.extract_installer()

    def test_missing_zip_is_refused(self, repo: UpdatesRepository) -> None:
        """Sem o zip também vira erro de verificação, não de sistema."""
        # When / Then
        with pytest.raises(UpdateVerificationError):
            repo.extract_installer()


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


class TestUpdatesRepositoryLaunchInstaller:
    @pytest.mark.parametrize('platform', ['darwin', 'linux'])
    def test_outside_windows_raises_update_error(
        self, repo: UpdatesRepository, monkeypatch: pytest.MonkeyPatch, platform: str
    ) -> None:
        """Fora do Windows a instalação falha com `UpdateError`, sem tentar rodar nada."""
        # Given
        popen = _Popen()
        monkeypatch.setattr(repository_module, 'sys', SimpleNamespace(platform=platform))
        monkeypatch.setattr(repository_module, 'subprocess', _fake_subprocess(popen))

        # When / Then
        with pytest.raises(UpdateError):
            repo.launch_installer(Path('setup.exe'))
        assert popen.calls == []

    def test_windows_runs_the_installer_detached(self, repo: UpdatesRepository, monkeypatch: pytest.MonkeyPatch) -> None:
        """No Windows o comando leva o instalador, as opções silenciosas e o log."""
        # Given
        popen = _Popen()
        monkeypatch.setattr(repository_module, 'sys', SimpleNamespace(platform='win32'))
        monkeypatch.setattr(repository_module, 'subprocess', _fake_subprocess(popen))

        # When
        repo.launch_installer(Path('setup.exe'))

        # Then
        command, kwargs = popen.calls[0]
        assert command[:5] == ['setup.exe', '/VERYSILENT', '/SUPPRESSMSGBOXES', '/NORESTART', '/CLOSEAPPLICATIONS']
        assert command[5].startswith('/LOG=') and command[5].endswith('update-install.log')
        assert kwargs['creationflags'] == 8 | 512 | 16777216

    def test_retries_without_breakaway(self, repo: UpdatesRepository, monkeypatch: pytest.MonkeyPatch) -> None:
        """Se o job proíbe o breakaway, tenta de novo sem ele."""
        # Given
        popen = _Popen(fail_times=1)
        monkeypatch.setattr(repository_module, 'sys', SimpleNamespace(platform='win32'))
        monkeypatch.setattr(repository_module, 'subprocess', _fake_subprocess(popen))

        # When
        repo.launch_installer(Path('setup.exe'))

        # Then
        assert [call[1]['creationflags'] for call in popen.calls] == [8 | 512 | 16777216, 8 | 512]

    def test_two_failures_raise_update_error(self, repo: UpdatesRepository, monkeypatch: pytest.MonkeyPatch) -> None:
        """Se as duas tentativas falham, o erro é de atualização."""
        # Given
        popen = _Popen(fail_times=2)
        monkeypatch.setattr(repository_module, 'sys', SimpleNamespace(platform='win32'))
        monkeypatch.setattr(repository_module, 'subprocess', _fake_subprocess(popen))

        # When / Then
        with pytest.raises(UpdateError):
            repo.launch_installer(Path('setup.exe'))
        assert len(popen.calls) == 2


class TestUpdatesRepositoryClear:
    def test_removes_everything_and_tolerates_absence(self, repo: UpdatesRepository, server: FakeServer) -> None:
        """Apaga zip, metadados e instalador; sem pasta nenhuma, não falha."""
        # Given
        _install_zip(repo, server, {'setup.exe': b'MZ'})
        repo.extract_installer()

        # When
        repo.clear()
        repo.clear()

        # Then
        assert not repo._dir.exists()


class TestUpdatesRepositoryLastCheck:
    def test_saved_moment_is_read_back(self, repo: UpdatesRepository) -> None:
        """O instante gravado volta igual, com fuso."""
        # Given
        moment = datetime(2026, 3, 5, 10, 20, 30, tzinfo=UTC)

        # When
        repo.save_last_check(moment)

        # Then
        read = UpdatesRepository().last_check()
        assert read == moment
        assert read.utcoffset() == timedelta(0)

    def test_offset_of_the_saved_moment_is_kept(self, repo: UpdatesRepository) -> None:
        """O fuso gravado volta como estava, não como o da máquina."""
        # Given
        moment = datetime(2026, 3, 5, 10, 20, tzinfo=timezone(timedelta(hours=-3)))

        # When
        repo.save_last_check(moment)

        # Then
        assert repo.last_check().utcoffset() == timedelta(hours=-3)

    def test_a_newer_save_replaces_the_older(self, repo: UpdatesRepository) -> None:
        """Gravar de novo troca o valor."""
        # Given
        repo.save_last_check(datetime(2026, 3, 5, tzinfo=UTC))

        # When
        repo.save_last_check(datetime(2026, 4, 6, tzinfo=UTC))

        # Then
        assert repo.last_check() == datetime(2026, 4, 6, tzinfo=UTC)

    def test_never_saved_is_none(self, repo: UpdatesRepository) -> None:
        """Sem gravação não há data."""
        # When
        moment = repo.last_check()

        # Then
        assert moment is None

    def test_corrupt_value_is_none(self, repo: UpdatesRepository) -> None:
        """Texto que não é data vira nulo, não erro."""
        # Given
        repo._cache.save('ontem à tarde', repository_module._CHECK_KEY)

        # When
        moment = repo.last_check()

        # Then
        assert moment is None
