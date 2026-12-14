# Gerar executável

Compilação do projeto em um instalador do Windows, com o app feito via [Nuitka](https://nuitka.net) — automatizada
pelo workflow `app-distribution`, que roda em [`Maria-Cacau-Actions`](https://github.com/Maria-Cacau/Maria-Cacau-Actions).
Não é mais necessário gerar o `.exe` localmente.

## Como funciona

1. O PR de release (workflow `pr-release`) bumpa a versão em `pyproject.toml` e é mergeado na `main`
2. O push na `main` com mudança em `pyproject.toml` dispara `app-distribution`
3. A action `build` roda o `scripts/build.bat` do próprio repo (grupo de extras `build`, que inclui
   `nuitka`) num runner Windows
4. A action `nuitka` lê os metadados do app direto do módulo (`__app_name__`, `__version__`,
   `__copyright__`, `__company__`, `__icon_win__`) e chama `python -m nuitka` com as flags de
   empacotamento
5. A action `inno-setup` empacota a pasta do app num instalador por usuário (`%LOCALAPPDATA%\Programs`,
   sem admin), com atalhos e desinstalador
6. A release recebe dois arquivos: o `.zip` com o instalador e o `latest.json`, assinado com o secret
   `RELEASE_SIGNING_KEY`

## Atualização automática

O app lê o `latest.json` da última release e só aceita o que foi assinado por uma das chaves públicas de
`features/updates/constants.py`. Três valores precisam continuar iguais entre o app e a CI:

| Valor | Onde | Se mudar |
|---|---|---|
| `app-id` | `app-distribution.yml` e `app-dev-release.yml` | A versão nova instala ao lado da antiga, em vez de por cima |
| `__app_name__` | `maria_cacau/__init__.py` | O instalador não percebe que o app ainda está aberto (mutex `<nome>Mutex`) |
| Chaves públicas | `features/updates/constants.py` | Os apps instalados recusam a versão nova |

As chaves são geradas com `kings signing-key`. A de reserva já está no app: para usá-la, basta publicar a
privada dela no secret.

O canal vem da branch do build, gravada por `scripts/write_app_info.py`: só o que sai da `main` é produção
e se atualiza. Versão de desenvolvimento nunca se atualiza e instala por cima da oficial: num computador da
loja, depois do teste, reinstalar a versão oficial.

## Rodar localmente (debug)

```bat
REM Windows — instala o grupo "build" (inclui nuitka) em vez do "dev" padrão
scripts\build.bat build
python -m nuitka ...  REM ver actions/nuitka/action.yml em Maria-Cacau-Actions pras flags exatas
```

Gerar o `.exe` só funciona numa máquina Windows.

## Saída

| Plataforma | Arquivo gerado |
|---|---|
| Windows | `MC Consultas <versão>.zip`, com o instalador dentro |

## Metadados do executável

Os metadados (nome, versão, copyright, empresa, ícone) são lidos automaticamente do `__init__.py`,
que por sua vez os lê do `pyproject.toml`. A versão é atualizada pelo workflow `pr-release`, não
manualmente.

## Dependência de build

O Nuitka está declarado como dependência opcional de build no `pyproject.toml`:

```toml
[project.optional-dependencies]
build = ["nuitka", "zstandard"]
```

Isso é convencional — ferramentas de empacotamento não devem entrar nas dependências normais do
projeto. `scripts/build.bat`/`build.sh` instalam esse grupo quando chamados com `build` como
argumento (`scripts\build.bat build`); sem argumento, instalam o grupo `dev` (padrão de
desenvolvimento local).

## Dependência carregada como dado

O Nuitka segue sozinho tudo que o app importa estaticamente. Arquivo de dados que não é `.py`, ou
módulo carregado de forma dinâmica, fica de fora do `.exe`: o build passa e o erro só aparece ao
abrir o executável, no Windows.

Caso atual: `zoneinfo`. O Windows não tem banco de fusos IANA, então o `zoneinfo` lê os arquivos do
pacote `tzdata`. Isso exige dois ajustes:

```toml
dependencies = [
    ...
    "tzdata; sys_platform == 'win32'"
]
```

```python
"--include-package-data=tzdata",
```

O primeiro fica neste repo. O segundo está no comando fixo da action `nuitka`, em
`Maria-Cacau-Actions`, desde a `2.1.0`. Sem ele, o `.exe` levanta `ZoneInfoNotFoundError` ao abrir.

O `keyring` segue a mesma lógica: descobre os backends por entry point, então o backend do Windows é
importado de forma estática em `core/storage/_keychain.py`:

```python
from keyring.backends.Windows import WinVaultKeyring
keyring.set_keyring(WinVaultKeyring())
```

O design system vem do pacote `mc-designsystem` (PyPI, versão fixa no `pyproject.toml`), que carrega
dados próprios (ícone do dialog em `mc_designsystem/assets`). Por isso `include-package-data` na
chamada da action precisa listar os dois pacotes, separados por espaço:

```yaml
include-package-data: tzdata mc_designsystem
```

Ao adicionar uma dependência que lê dados do próprio pacote ou descobre plugins dinamicamente,
conferir se ela precisa de flag de inclusão no Nuitka.
