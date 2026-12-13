# driver

Deixa uma IA (ou você) manusear o app Maria Cacau em desenvolvimento, como uma pessoa faria, por
comandos de terminal. É ferramenta de desenvolvimento: não faz parte do app nem dos testes
automatizados, e não entra no pacote nem no executável.

O app sobe num processo em segundo plano, **sempre isolado**: ambiente `test` (dados fictícios),
offscreen (nenhuma janela na tela), `HOME` e temporários descartáveis, chaveiro desligado e, no
macOS, dentro do `sandbox-exec` sem rede IP de saída e sem acesso a `~/.mariacacau` nem aos
chaveiros. O processo recusa iniciar se alguma dessas travas faltar.

## Comandos

Da raiz do repositório, `python -m tools.driver <comando>`. Todos aceitam `--session NOME`
(padrão `default`); a maioria aceita `--json`.

| Comando | O que faz |
| --- | --- |
| `open` | sobe o app e volta quando a inicialização terminou; sessão já aberta é erro |
| `tree [ID]` | o que está visível: id, tipo, texto ou valor, `[desabilitado]`; com diálogo aberto, mostra o diálogo |
| `click ID` | clica (botões, itens da sidebar, abas como `products.tabs.option.day`) |
| `set ID VALOR` | digita texto ou data (`dd/mm/aaaa`) |
| `press ID TECLA` | aperta uma tecla (`Enter`, `Escape`, `Tab`, `Ctrl+A`) |
| `read ID` | valor completo: tabela, texto, data |
| `shot ARQUIVO [--id ID]` | print da janela (com o diálogo por cima) ou de um elemento |
| `wait [--timeout S]` | espera o app assentar |
| `status` | estado da sessão; sessão morta é reconhecida e limpa |
| `close` | encerra o app e apaga a pasta da sessão |

`click`, `set` e `press` só voltam quando o app assentou: pedidos em andamento terminados e
eventos processados, ou um diálogo aberto. Passado o limite (`--timeout`, 10 s), avisam que ainda
está carregando, sem travar. Erros saem com código 1 e uma linha que diz o que fazer.

Elemento interativo sem identificador aparece como `[sem id]`. O diálogo do app (`DSDialog`) não
recebe identificador do app, então o driver o chama de `dialog`: `dialog.title`, `dialog.message`,
`dialog.action.<papel>` (ex.: `dialog.action.destructive`, `dialog.action.cancel`). `press dialog
Escape` fecha qualquer diálogo modal.

Um processo sem comando por 30 minutos encerra sozinho.

## Exemplo

```sh
python -m tools.driver open
python -m tools.driver click sidebar.item.settings
python -m tools.driver click settings.cert_clear
python -m tools.driver tree
# dialog dialog "Limpar certificado" = Tem certeza que deseja remover o certificado salvo?
#   button dialog.action.destructive "Limpar"
#   button dialog.action.cancel "Cancelar"
python -m tools.driver click dialog.action.cancel
python -m tools.driver shot /tmp/configuracoes.png
python -m tools.driver close
```

## Estrutura

| Módulo | Responsabilidade |
| --- | --- |
| `cli` | argumentos, saída em texto e JSON, código de saída |
| `client` | fala com o app pelo socket local (uma linha JSON por pedido) |
| `lifecycle` | `open`, `status` e `close`: lança o processo isolado e limpa a sessão |
| `session` | pasta da sessão (0700), endereço do socket, metadados |
| `isolation` | ambiente, perfil do `sandbox-exec` e conferência das travas |
| `data_mode` | de onde vêm os dados do app (hoje, os fictícios) |
| `runner` | o processo do app: confere o isolamento, sobe app, janela e servidor |
| `server` | `QLocalServer` no loop do Qt; um pedido por vez; encerra por inatividade |
| `actions` | os comandos sobre a janela, com `QTest` no widget real |
| `locate` | acha o widget pelo identificador, sugere parecidos, recusa invisível e desabilitado |
| `describe` / `element` | descrição compacta do que está visível |
| `waiting` | pedidos em andamento (`bus.request_started/finished`) e espera de assentar |
| `protocol` | mensagens JSON e `DriverError` |
