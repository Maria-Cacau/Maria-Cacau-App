# driver

Deixa uma IA (ou você) manusear o app Maria Cacau em desenvolvimento, como uma pessoa faria, por
comandos de terminal. É ferramenta de desenvolvimento: não faz parte do app nem dos testes
automatizados, e não entra no pacote nem no executável.

O app sobe num processo em segundo plano, **sempre isolado**: offscreen (nenhuma janela na tela), `HOME`
e temporários descartáveis, chaveiro desligado e, no macOS, dentro do `sandbox-exec` sem acesso aos chaveiros.
Por padrão usa dados fictícios (ambiente `test`), sem rede IP de saída e sem acesso a `~/.mariacacau`; com
`open --real`, os dados reais, só para leitura (ver [Dados reais](#dados-reais-só-para-leitura)). O processo
recusa iniciar se alguma dessas travas faltar.

## Comandos

Da raiz do repositório, `python -m tools.driver <comando>`. Todos aceitam `--session NOME`
(padrão `default`); a maioria aceita `--json`.

| Comando | O que faz |
| --- | --- |
| `open [--real]` | sobe o app e volta quando a inicialização terminou; sessão já aberta é erro; `--real` usa os dados reais, só para leitura |
| `tree [ID]` | o que está visível: id, tipo, texto ou valor, `[desabilitado]`; com diálogo aberto, mostra o diálogo |
| `click ID` | clica (botões, itens da sidebar, abas como `products.tabs.option.day`) |
| `set ID VALOR` | digita texto ou data (`dd/mm/aaaa`) |
| `press ID TECLA` | aperta uma tecla (`Enter`, `Escape`, `Tab`, `Ctrl+A`) |
| `read ID` | valor completo: tabela, texto, data |
| `shot ARQUIVO [--id ID]` | print da janela (com o diálogo por cima) ou de um elemento |
| `wait [--timeout S]` | espera o app assentar |
| `requests [--last N] [--clear]` | as requests do app desde a abertura (ou desde o `--clear`), uma linha cada |
| `request N [--save ARQUIVO]` | pedido e resposta completos; `--save` grava o corpo da resposta em JSON |
| `respond MÉTODO CAMINHO [...]` | troca a próxima resposta que casar, sem chegar ao backend |
| `respond --list` / `respond --clear [N]` | mostra as regras ativas / remove a regra N ou todas |
| `call MÉTODO CAMINHO [--param k=v] [--body JSON]` | chama o backend direto, sem passar pela tela |
| `status` | estado da sessão; sessão morta é reconhecida e limpa |
| `close` | encerra o app e apaga a pasta da sessão |

`click`, `set` e `press` só voltam quando o app assentou: pedidos em andamento terminados e
eventos processados, ou um diálogo aberto. Passado o limite (`--timeout`, 10 s), avisam que ainda
está carregando, sem travar. Dizem também quantas requests a ação causou e quais falharam
(`ok · 2 request(s); falharam: #5 GET /orders?... 500`). Com `--no-wait` voltam na hora, sem
esperar: serve para ver a tela carregando (`tree`, `shot`) enquanto uma resposta está atrasada, e
depois `wait` espera terminar. Erros saem com código 1 e uma linha que diz o que fazer.

Elemento interativo sem identificador aparece como `[sem id]`. O diálogo do app (`DSDialog`) não
recebe identificador do app, então o driver o chama de `dialog`: `dialog.title`, `dialog.message`,
`dialog.action.<papel>` (ex.: `dialog.action.destructive`, `dialog.action.cancel`). `press dialog
Escape` fecha qualquer diálogo modal.

Um processo sem comando por 30 minutos encerra sozinho.

## Dados reais, só para leitura

`python -m tools.driver open --real` sobe o app com os dados reais da máquina (a pasta `~/.mariacacau`), para conferir
se o que vem da planilha de verdade está certo. `open`, `status` e `tree` abrem com `DADOS REAIS · só leitura`. O modo vale
pela sessão toda: para trocar, feche e abra outra sessão. Sem `--real` nada muda: dados fictícios.

| Trava | Como |
| --- | --- |
| Planilha só leitura | escopo `spreadsheets.readonly` no Google; no processo, `update_order`, `batch_update` e qualquer chamada do gspread que não seja de leitura são recusados |
| Nada vai à Meta | `ensure_configured`, `send_event` e a leitura da credencial são recusados (o app mostra "o envio para a Meta está desligado"); o token nunca é lido |
| Sem chaveiro | o app cai no caminho de "só arquivo"; a credencial do Google precisa estar em arquivo na pasta real, senão o `open --real` diz isso e não sobe |
| Pasta real nunca escrita | o app lê dela e grava numa camada em memória que some ao fechar (limpar certificado, conectar, renomear e remover planilha funcionam na tela); no macOS o sandbox nega escrita na pasta real, e a partida prova o perfil tentando escrever numa pasta de prova da sessão |
| Rede | só HTTPS para o Google (`googleapis.com`, `accounts.google.com`, `oauth2.google.com`); fora o pedido de token, só GET e HEAD |
| Nada de dado real em repositório | `shot` e `request --save` recusam gravar dentro de um repositório git ou da pasta real |

Se qualquer trava não puder ser instalada, o app não sobe. Fora do macOS não há sandbox: valem as travas do processo.

O que o modo real **não** faz: não grava na planilha, não envia nada para a Meta, não lê o chaveiro nem o token da Meta, não altera
a pasta real e não guarda o que o app gravou por cima. Também não cobre outro caminho de HTTP que não seja o `requests`
(o app só usa esse).

## Rede: ver as requests e trocar a resposta

Como numa ferramenta de proxy ao lado do simulador. O driver entra na camada de rede do app
(`override` do client) sem mudar o app: a request segue pela thread e pelos signals de sempre, e a
resposta trocada percorre o mesmo caminho de sucesso ou de erro, até o diálogo que a tela mostra.

```sh
python -m tools.driver click products.query
python -m tools.driver requests
# #2 GET /orders?start=07/12/2026&end=13/12/2026 200 8ms 2.9KB
python -m tools.driver request 2 --save /tmp/pedidos.json     # edite o JSON salvo
python -m tools.driver respond GET /orders --body-file /tmp/pedidos.json
python -m tools.driver click products.query                   # a tela com a resposta trocada
python -m tools.driver respond GET /orders --status 401 --body '{"code": "DS05", "user_message": "...", "dev_message": "..."}'
python -m tools.driver respond GET '/orders/*' --delay 4      # só atrasa; a resposta vem do backend
python -m tools.driver click products.query --no-wait
python -m tools.driver shot /tmp/carregando.png               # o carregamento
python -m tools.driver wait
```

- **`requests`**: número, método, caminho com parâmetros, status, duração e tamanho. Marcas:
  `[trocada]`, `[atrasada Ns]`, `[driver]` (veio de `call`) e `[em andamento]`. Guarda as últimas
  200; um número que saiu do histórico diz isso.
- **`respond`**: o caminho é exato ou tem `*` (vale qualquer trecho). `--times` é quantas respostas
  trocar (padrão 1; `0` = sempre). `--status` sem `--body` devolve `{}`; `--body` sem `--status`, 200;
  `--delay` sozinho atrasa de verdade e a resposta vem do backend. A resposta do contrato de erro do
  backend é `{"code", "user_message", "dev_message"}`. Regra cujo método e caminho não casam com
  nenhuma rota do backend é registrada com um aviso, e `respond --list` mostra quantas vezes cada
  regra casou.
- **`call`**: vai direto ao backend, sem regras, numa thread própria (não trava o app nem o `wait`),
  e aparece em `requests` como `[driver]`.
- Entrada inválida (JSON, método, status, número de request ou de regra inexistente) sai com código 1
  e uma linha dizendo o que fazer.

### Segredos

Nada secreto é mostrado nem gravado: o driver guarda o tráfego já mascarado (`[mascarado]`), então
`requests`, `request`, `--save`, `--json` e `respond --list` nunca o têm. Mascara o valor de qualquer
campo, cabeçalho ou parâmetro cujo nome indique senha, token, segredo, credencial, certificado,
chave privada ou cookie (em qualquer nível do JSON), texto com cabeçalho de chave privada e o corpo
inteiro, pedido e resposta, de `/auth`. A resposta trocada que o app recebe é a que você mandou,
sem máscara; só o que o driver mostra é mascarado.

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
| `data_mode` | de onde vêm os dados do app (fictícios ou reais) e a instalação das travas do modo real |
| `overlay` / `patching` | camada de escrita em memória por cima da pasta real; trocas de atributo desfazíveis |
| `real_storage` / `real_sheets` / `real_meta` / `real_network` / `real_errors` | as travas do modo real: storages e chaveiro, planilha, Meta, rede e os erros que o app mostra |
| `output_guard` | recusa gravar em repositório git ou na pasta real |
| `runner` | o processo do app: confere o isolamento, sobe app, janela e servidor |
| `server` | `QLocalServer` no loop do Qt; um pedido por vez; encerra por inatividade |
| `actions` | os comandos sobre a janela, com `QTest` no widget real |
| `locate` | acha o widget pelo identificador, sugere parecidos, recusa invisível e desabilitado |
| `describe` / `element` | descrição compacta do que está visível |
| `traffic` | o client de rede do driver: grava as últimas 200 requests, aplica as regras de troca e atraso |
| `masking` | máscara de segredos de tudo que o driver mostra ou grava |
| `network` | `requests`, `request`, `respond` e `call`; `call` roda em thread própria |
| `waiting` | pedidos em andamento (`bus.request_started/finished`) e espera de assentar |
| `protocol` | mensagens JSON e `DriverError` |
