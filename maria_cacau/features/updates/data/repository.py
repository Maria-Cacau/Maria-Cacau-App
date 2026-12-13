import hashlib
import json
import re
import shutil
import subprocess
import sys
import zipfile
from collections.abc import Callable
from dataclasses import asdict
from datetime import datetime
from pathlib import Path

import requests

from maria_cacau.core.environment import DATA_DIR
from maria_cacau.core.storage import CacheStorage

from ..domain.errors import UpdateCancelledError, UpdateError, UpdateVerificationError
from ..domain.models import ReleaseModel, parse_version

MANIFEST_URL = 'https://github.com/Maria-Cacau/Maria-Cacau-App/releases/latest/download/latest.json'
ASSET_URL_PREFIX = 'https://github.com/Maria-Cacau/Maria-Cacau-App/releases/download/'

_MANIFEST_TIMEOUT = (10, 15)
_DOWNLOAD_TIMEOUT = (10, 30)
_CHUNK_SIZE = 64 * 1024
_SHA256_RE = re.compile(r'[0-9a-fA-F]{64}')
_CHECK_KEY = 'update-check'

_INSTALLER_ARGS = ['/VERYSILENT', '/SUPPRESSMSGBOXES', '/NORESTART', '/CLOSEAPPLICATIONS']


def _parse_release(raw: object) -> ReleaseModel:
    """O manifesto vem da rede: só um asset do release oficial é aceito, nunca outro endereço."""
    if not isinstance(raw, dict):
        raise UpdateError('Manifesto de atualização inválido.')
    version, url, sha256, size = (raw.get(k) for k in ('version', 'url', 'sha256', 'size'))
    if not isinstance(version, str) or not isinstance(url, str) or not isinstance(sha256, str):
        raise UpdateError('Manifesto de atualização incompleto.')
    if isinstance(size, bool) or not isinstance(size, int) or size <= 0:
        raise UpdateError('Tamanho inválido no manifesto de atualização.')
    try:
        parse_version(version)
    except ValueError as error:
        raise UpdateError(str(error)) from error
    if not url.startswith(ASSET_URL_PREFIX):
        raise UpdateError('Endereço do arquivo de atualização não é do release oficial.')
    if not _SHA256_RE.fullmatch(sha256):
        raise UpdateError('Hash inválido no manifesto de atualização.')
    return ReleaseModel(version=version, url=url, sha256=sha256.lower(), size=size)


class UpdatesRepository:
    def __init__(self) -> None:
        self._dir      = DATA_DIR / 'updates'
        self._zip      = self._dir / 'update.zip'
        self._part     = self._dir / 'update.zip.part'
        self._meta     = self._dir / 'release.json'
        self._setup    = self._dir / 'setup.exe'
        self._cache    = CacheStorage(DATA_DIR)

    def fetch_latest(self) -> ReleaseModel:
        response = requests.get(MANIFEST_URL, timeout=_MANIFEST_TIMEOUT)
        response.raise_for_status()
        return _parse_release(response.json())

    def download(
        self,
        release: ReleaseModel,
        on_progress: Callable[[int], None],
        cancelled: Callable[[], bool],
    ) -> None:
        self.clear()
        self._dir.mkdir(parents=True, exist_ok=True)
        try:
            self._download_part(release, on_progress, cancelled)
            self._promote_part(release)
        except BaseException:
            self._part.unlink(missing_ok=True)
            raise

    def _download_part(
        self,
        release: ReleaseModel,
        on_progress: Callable[[int], None],
        cancelled: Callable[[], bool],
    ) -> None:
        """Grava em disco calculando o hash, para não ler o arquivo de novo no fim."""
        digest   = hashlib.sha256()
        received = 0
        with (
            requests.get(release.url, stream=True, timeout=_DOWNLOAD_TIMEOUT) as response,
            open(self._part, 'wb') as file,
        ):
            response.raise_for_status()
            for chunk in response.iter_content(_CHUNK_SIZE):
                if cancelled():
                    raise UpdateCancelledError('Download cancelado.')
                received += len(chunk)
                if received > release.size:
                    raise UpdateVerificationError('O arquivo é maior que o esperado.')
                file.write(chunk)
                digest.update(chunk)
                on_progress(received)
        if received != release.size:
            raise UpdateVerificationError('O arquivo baixado está incompleto.')
        if digest.hexdigest() != release.sha256:
            raise UpdateVerificationError('O hash do arquivo baixado não confere.')

    def _promote_part(self, release: ReleaseModel) -> None:
        """Só o arquivo conferido ganha o nome final: existir `update.zip` já quer dizer pronto."""
        self._part.replace(self._zip)
        self._meta.write_text(json.dumps(asdict(release)), encoding='utf-8')

    def read_ready(self) -> ReleaseModel | None:
        """Não recalcula o hash: isso fica para o `verify`, imediatamente antes de instalar."""
        if not self._zip.is_file():
            return None
        try:
            return _parse_release(json.loads(self._meta.read_text(encoding='utf-8')))
        except (OSError, ValueError, UpdateError):
            return None

    def verify(self, release: ReleaseModel) -> None:
        if not self._zip.is_file():
            raise UpdateVerificationError('O arquivo da atualização não existe.')
        digest = hashlib.sha256()
        with open(self._zip, 'rb') as file:
            for chunk in iter(lambda: file.read(_CHUNK_SIZE), b''):
                digest.update(chunk)
        if digest.hexdigest() != release.sha256:
            raise UpdateVerificationError('O hash do arquivo da atualização não confere.')

    def extract_installer(self) -> Path:
        """Grava sempre em `setup.exe`: o nome do membro do zip nunca decide o caminho de destino."""
        try:
            with zipfile.ZipFile(self._zip) as archive:
                executables = [m for m in archive.infolist()
                               if not m.is_dir() and m.filename.lower().endswith('.exe')]
                if len(executables) != 1:
                    raise UpdateVerificationError('O zip deve conter exatamente um instalador.')
                with archive.open(executables[0]) as source, open(self._setup, 'wb') as target:
                    shutil.copyfileobj(source, target)
        except (zipfile.BadZipFile, OSError) as error:
            raise UpdateVerificationError('O arquivo da atualização não pôde ser aberto.') from error
        return self._setup

    def launch_installer(self, path: Path) -> None:
        if sys.platform != 'win32':
            raise UpdateError('A instalação automática só existe no Windows.')
        command = [str(path), *_INSTALLER_ARGS, f'/LOG={DATA_DIR / "update-install.log"}']
        flags   = subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP
        try:
            # O instalador precisa sobreviver ao app, que fecha logo em seguida; se o app roda
            # dentro de um job que proíbe o breakaway, o Popen falha e tenta sem ele.
            subprocess.Popen(command, creationflags=flags | subprocess.CREATE_BREAKAWAY_FROM_JOB,
                             close_fds=True)
        except OSError:
            try:
                subprocess.Popen(command, creationflags=flags, close_fds=True)
            except OSError as error:
                raise UpdateError('Não foi possível iniciar o instalador.') from error

    def clear(self) -> None:
        """Ignora erro: logo após reabrir, o `setup.exe` ainda pode estar em uso pelo instalador."""
        shutil.rmtree(self._dir, ignore_errors=True)

    def last_check(self) -> datetime | None:
        raw = self._cache.retrieve(_CHECK_KEY)
        try:
            return datetime.fromisoformat(raw) if raw else None
        except (TypeError, ValueError):
            return None

    def save_last_check(self, moment: datetime) -> None:
        self._cache.save(moment.isoformat(), _CHECK_KEY)
