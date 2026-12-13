"""Isolamento do processo do app: ambiente, perfil de sandbox e conferência na partida.

A máquina de desenvolvimento tem credenciais reais; o app sobe sempre com HOME descartável, sem
chaveiro, em modo offscreen e, no macOS, dentro do `sandbox-exec` sem rede IP de saída."""

import errno
import os
import socket
import sys
from collections.abc import Callable, Mapping, Sequence
from pathlib import Path

from . import data_mode

KEYRING_BACKEND = "keyring.backends.fail.Keyring"
PLATFORM = "offscreen"
_DROPPED = ("DBUS_SESSION_BUS_ADDRESS", "GOOGLE_APPLICATION_CREDENTIALS", "SSH_AUTH_SOCK")
_KEYCHAIN_SERVICES = (
    '(deny mach-lookup (global-name "com.apple.SecurityServer")'
    ' (global-name "com.apple.securityd.xpc") (global-name "com.apple.securityd"))'
)
_PROBE_ADDRESS = ("127.0.0.1", 9)


def home_path(session_dir: Path) -> Path:
    return session_dir / "home"


def tmp_path(session_dir: Path) -> Path:
    return session_dir / "tmp"


def real_homes() -> tuple[Path, ...]:
    """Pastas pessoais reais do usuário: a do ambiente e a do cadastro do sistema, sem repetição."""
    homes = [Path.home()]
    if sys.platform != "win32":
        import pwd
        homes.append(Path(pwd.getpwuid(os.getuid()).pw_dir))
    unique: dict[str, Path] = {}
    for home in homes:
        unique.setdefault(str(home), home)
        unique.setdefault(str(home.resolve()), home.resolve())
    return tuple(unique.values())


def build_environment(base: Mapping[str, str], session_dir: Path) -> dict[str, str]:
    """Ambiente do app: o do usuário sem o que dá acesso a credenciais, com HOME e temporários dentro
    da pasta da sessão e as travas obrigatórias por cima."""
    environment = {key: value for key, value in base.items() if key not in _DROPPED}
    home, tmp = home_path(session_dir), tmp_path(session_dir)
    environment.update({
        "HOME": str(home),
        "USERPROFILE": str(home),
        "APPDATA": str(home / "AppData" / "Roaming"),
        "LOCALAPPDATA": str(home / "AppData" / "Local"),
        "XDG_CONFIG_HOME": str(home / ".config"),
        "XDG_DATA_HOME": str(home / ".local" / "share"),
        "XDG_CACHE_HOME": str(home / ".cache"),
        "TMPDIR": str(tmp),
        "TEMP": str(tmp),
        "TMP": str(tmp),
        "QT_QPA_PLATFORM": PLATFORM,
        "PYTHON_KEYRING_BACKEND": KEYRING_BACKEND,
        **data_mode.environment(),
    })
    return environment


def prepare_directories(session_dir: Path) -> None:
    home_path(session_dir).mkdir(exist_ok=True)
    tmp_path(session_dir).mkdir(exist_ok=True)


def _quote(path: Path) -> str:
    return str(path).replace("\\", "\\\\").replace('"', '\\"')


def sandbox_profile(homes: Sequence[Path]) -> str:
    """Perfil do `sandbox-exec`: tudo liberado, menos rede IP de saída, serviços de chaveiro e a
    pasta de dados e os chaveiros das pastas pessoais indicadas."""
    paths = " ".join(
        f'(subpath "{_quote(home / name)}")'
        for home in homes
        for name in (".mariacacau", "Library/Keychains")
    )
    return "\n".join([
        "(version 1)",
        "(allow default)",
        "(deny network-outbound (remote ip))",
        _KEYCHAIN_SERVICES,
        f"(deny file-read* file-write* {paths})",
        "",
    ])


def wrap_command(argv: Sequence[str], profile: Path, platform: str = sys.platform) -> list[str]:
    """No macOS, executa dentro do `sandbox-exec`; nos demais sistemas, o comando como está."""
    if platform == "darwin":
        return ["sandbox-exec", "-f", str(profile), *argv]
    return list(argv)


def sandbox_active(connect: Callable[[tuple[str, int]], None] | None = None) -> bool:
    """Prova que a rede IP de saída está negada tentando abrir uma conexão local: sob o perfil a
    tentativa é recusada pelo sistema (EPERM); sem ele, a porta recusa por outro motivo."""
    def attempt(address: tuple[str, int]) -> None:
        with socket.socket() as probe:
            probe.settimeout(0.5)
            probe.connect(address)

    try:
        (connect or attempt)(_PROBE_ADDRESS)
    except OSError as error:
        return error.errno in (errno.EPERM, errno.EACCES)
    return False


def violations(environ: Mapping[str, str], session_dir: Path) -> list[str]:
    """Travas obrigatórias que o ambiente do processo não cumpre."""
    problems = data_mode.violations(environ)
    expected = {
        "QT_QPA_PLATFORM": PLATFORM,
        "PYTHON_KEYRING_BACKEND": KEYRING_BACKEND,
    }
    problems += [f"{name} deve ser {value!r}" for name, value in expected.items() if environ.get(name) != value]
    home = home_path(session_dir)
    if Path(environ.get("HOME", "")).resolve() != home.resolve():
        problems.append(f"HOME deve ser {str(home)!r}")
    return problems
