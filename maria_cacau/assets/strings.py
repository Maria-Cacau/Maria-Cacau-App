from maria_cacau import __app_name__

APP_TITLE = __app_name__

# ── Formatos ──────────────────────────────────────────────────────────────────

CURRENCY_BRL = "R$ {value}"

# ── Relatórios ────────────────────────────────────────────────────────────────

SAVE_REPORT_TITLE  = "Salvar resumo"
SAVE_REPORT_FILTER = "Texto (*.txt)"

# ── Botões ────────────────────────────────────────────────────────────────────

BTN_LER_PLANILHA = "Ler planilha"
BTN_ATIVAR       = "Ativar"
BTN_ATUALIZAR    = "Atualizar"
BTN_OK           = "OK"
BTN_COPIAR       = "Copiar"
BTN_VERIFICAR    = "Verificar"
BTN_DOWNLOAD     = "Download"
BTN_SALVAR       = "Salvar"
BTN_BUSCAR       = "Buscar"
BTN_FECHAR       = "Fechar"
BTN_CANCELAR     = "Cancelar"
BTN_ENVIAR_META  = "Enviar para a Meta"

# ── Estados das áreas de texto ────────────────────────────────────────────────

TXT_SEM_PLANILHA         = "Nenhuma planilha foi selecionada."
TXT_ATIVAR_INSTRUCAO     = 'Pressiona "ativar" para desbloquear essa área.'

# ── Menus ─────────────────────────────────────────────────────────────────────

MNU_ARQUIVO           = "Arquivo"
MNU_FUNCIONALIDADES   = "Funcionalidades"
MNU_SEGURANCA         = "Segurança"
MNU_AJUDA             = "Ajuda"

ACT_VALIDAR_CPF           = "Validador de CPF"
ACT_META_CONVERSAO        = "Enviar conversão para a Meta"
ACT_CONECTAR_PLANILHA     = "Conectar nova planilha"
ACT_PLANILHAS_CONECTADAS  = "Planilhas conectadas"
ACT_SELECIONAR_PLANILHA   = "Selecionar"
ACT_REMOVER_PLANILHA      = "Remover planilha"
ACT_CONFIGURAR_CERT       = "Configurar certificado"
ACT_LIMPAR_CERT           = "Limpar certificado"
ACT_DOCUMENTACAO          = "Documentação"
URL_DOCUMENTACAO          = "https://github.com/Maria-Cacau/.github/wiki"
ACT_REPORTAR_PROBLEMA     = "Reportar problema"
URL_REPORTAR_PROBLEMA     = "https://github.com/Maria-Cacau/.github/wiki/troubleshooting"
ACT_LANÇAMENTO            = "Atualizações"
URL_LANÇAMENTO            = "https://github.com/Maria-Cacau/Maria-Cacau-App/releases"

# ── Diálogos ──────────────────────────────────────────────────────────────────

DLG_CERT_TITULO        = "Selecione o certificado"
DLG_CERT_FILTRO        = "JSON (*.json)"
DLG_LIMPAR_CERT_TITULO = "Limpar certificado"
DLG_LIMPAR_CERT_MSG    = "Tem certeza que deseja remover o certificado salvo?"

DLG_PLANILHA_EXISTENTE_TITULO  = "Planilha já cadastrada"
DLG_PLANILHA_EXISTENTE_MSG     = 'Esta planilha já está salva com o nome "{nome}". Deseja renomear?'
DLG_REMOVER_PLANILHA_TITULO    = "Remover planilha"
DLG_REMOVER_PLANILHA_MSG       = 'Deseja remover a planilha "{nome}"? Esta ação não pode ser desfeita.'
DLG_RENOMEAR_TITULO            = "Renomear planilha"
DLG_RENOMEAR_DESC              = "Escolha como a planilha aparece no app."
DLG_RENOMEAR_MSG               = "Novo nome:"
DLG_RENOMEAR_VAZIO             = "Informe um nome para a planilha"
DLG_ACAO_LIMPAR                = "Limpar"
DLG_ACAO_REMOVER               = "Remover"
DLG_ACAO_RENOMEAR              = "Renomear"

DLG_CPF_TITULO                 = "Validador de CPF"
DLG_CPF_LBL_CPF               = "CPF:"

DLG_META_TITULO                = "Enviar conversão para a Meta"
DLG_META_PLACEHOLDER           = "Ex: 26512"
DLG_META_ERRO_TITULO           = "Erro {code}"
DLG_META_CAMPO_PEDIDO          = "Pedido"
DLG_META_CAMPO_CLIENTE         = "Cliente"
DLG_META_CAMPO_TELEFONE        = "Telefone"
DLG_META_CAMPO_EMAIL           = "E-mail"
DLG_META_CAMPO_VALOR           = "Valor total"
DLG_META_CAMPO_PAGAMENTO       = "1º pagamento"
DLG_META_CAMPO_NOME            = "Nome e sobrenome"
DLG_META_CAMPO_CEP             = "CEP"
DLG_META_CAMPO_CIDADE          = "Cidade / UF"

DLG_CONECTAR_TITULO            = "Conectar com planilha"
DLG_CONECTAR_LBL_LINK          = "Link da planilha:"
DLG_CONECTAR_LBL_NOME          = "Nome:"
DLG_CONECTAR_PLACEHOLDER_LINK  = "https://docs.google.com/spreadsheets/d/..."
DLG_CONECTAR_PLACEHOLDER_NOME  = "Ex: Maria Cacau"

# ── Labels ────────────────────────────────────────────────────────────────────

LBL_CPF_INSTRUCAO  = "INSIRA O CPF NO CAMPO ACIMA"
LBL_EM_BREVE       = "Em breve..."
LBL_NAO_INFORMADO = "não informado"

# ── Meta (conversão) ──────────────────────────────────────────────────────────

META_SUBTITLE            = "Um pedido por vez — confere os dados e envia a compra para a Meta"
META_FIELD_NUMBER        = "Número do pedido"
META_EMPTY_TITLE         = "Nenhum pedido buscado"
META_EMPTY_MESSAGE       = "Digite o número do pedido e clique em Buscar."
META_SECTION_STATUS      = "Situação"
META_SECTION_DATA        = "Dados enviados à Meta"
META_BTN_RETRY           = "Tentar novamente"
META_READY               = "Pronto para enviar"
META_READY_INCOMPLETE    = "Pode ser enviado, com dados incompletos"
META_ALREADY_SENT        = "Já enviado para a Meta em {date}"
META_ALREADY_SENT_NO_DATE = "Já enviado para a Meta"
META_OUTSIDE_WINDOW      = "Fora do prazo da Meta — pagamento em {date}, limite de {days} dias"
META_NO_CONTACT          = "Sem telefone e sem e-mail — não é possível enviar"
META_NO_PAYMENT_DATE     = "Sem data do 1º pagamento — não é possível enviar"
META_NOT_FOUND           = "Pedido {number} não encontrado na planilha"
META_SENT                = "Enviado para a Meta em {date}"
META_SEND_FAILED         = "Não foi possível enviar"
META_MISSING_NOTE        = "{missing} — a Meta terá menos chance de reconhecer o cliente"
META_MISSING_EMAIL       = "e-mail"
META_MISSING_ZIP         = "CEP"
META_MISSING_CITY        = "cidade"
META_MISSING_LAST_NAME   = "sobrenome"
META_NO_LAST_NAME        = "sem sobrenome"

# ── Status bar ────────────────────────────────────────────────────────────────

SB_SEM_CREDENCIAIS = "Credenciais não configuradas"
SB_SEM_PLANILHA    = "Credenciais: configuradas     Nenhuma planilha selecionada"
SB_PLANILHA        = "Credenciais: configuradas     Planilha selecionada: {nome} — {id}"
SB_CARREGANDO      = "Realizando consulta..."
SB_SUCESSO         = "Consulta realizada"

# ── Sidebar ───────────────────────────────────────────────────────────────────

SIDEBAR_PROFILE_TITLE    = "Maria Cacau"
SIDEBAR_PROFILE_SUBTITLE = "Consultas"
SIDEBAR_PROFILE_INITIALS = "MC"
SIDEBAR_GROUP_QUERIES    = "Consultas"
SIDEBAR_GROUP_INTEGRATIONS = "Integrações"
SIDEBAR_NAV_PRODUCTS     = "Produtos"
SIDEBAR_NAV_DELIVERIES   = "Entregas"
SIDEBAR_NAV_META         = "Meta"

# ── Produtos ──────────────────────────────────────────────────────────────────

PRODUCTS_TITLE            = "Resumo de Produtos"
PRODUCTS_SUBTITLE         = "Itens a expedir no período — visão consolidada, por dia e por pedido"
PRODUCTS_DATE_START       = "Data inicial"
PRODUCTS_DATE_END         = "Data final"
PRODUCTS_QUERY            = "Consultar"
PRODUCTS_CLEAR            = "Limpar"
PRODUCTS_EMPTY            = "Selecione um intervalo de datas e clique em <b>Consultar</b>"
PRODUCTS_STAT_ORDERS      = "Pedidos"
PRODUCTS_STAT_ORDERS_SUB  = "no período"
PRODUCTS_STAT_ITEMS       = "Itens a expedir"
PRODUCTS_STAT_ITEMS_SUB   = "unidades / kits"
PRODUCTS_STAT_UNIQUE      = "SKUs únicos"
PRODUCTS_STAT_UNIQUE_SUB  = "produtos diferentes"
PRODUCTS_SECTION_ALL      = "Produtos do período"
PRODUCTS_COLUMN_PRODUCT   = "Produto"
PRODUCTS_COLUMN_TOTAL     = "Total"
PRODUCTS_QUANTITY         = "{quantity} un"
PRODUCTS_TOTAL_LABEL      = "Total geral"
PRODUCTS_TOTAL_QUANTITY   = "{quantity} un/kits"
PRODUCTS_TAB_PERIOD       = "Resumo do Período"
PRODUCTS_TAB_DAY          = "Por Dia"
PRODUCTS_TAB_ORDER        = "Por Pedido"
PRODUCTS_COLUMN_QUANTITY  = "Qtd"
PRODUCTS_ORDERS_COUNT     = "{count} pedido(s)"
PRODUCTS_DAY_SUMMARY      = "{orders} · {items} itens"
PRODUCTS_ORDER_NUMBER     = "#{number}"
PRODUCTS_SAVE_FILENAME    = "resumo-produtos_{start}_{end}.txt"

# ── Entregas ──────────────────────────────────────────────────────────────────

DELIVERIES_TITLE            = "Resumo de Entregas"
DELIVERIES_SUBTITLE         = "Entregas previstas a partir de uma data, com indicação de pendências"
DELIVERIES_DATE             = "A partir de"
DELIVERIES_QUERY            = "Consultar"
DELIVERIES_CLEAR            = "Limpar"
DELIVERIES_EMPTY_TITLE      = "Nenhuma consulta realizada"
DELIVERIES_EMPTY_MESSAGE    = "Selecione uma data e clique em Consultar"
DELIVERIES_STAT_TOTAL       = "Total de entregas"
DELIVERIES_STAT_TOTAL_SUB   = "a partir de {date}"
DELIVERIES_STAT_PENDENT     = "Pag. pendentes"
DELIVERIES_STAT_PENDENT_SUB = "pagamentos em aberto"
DELIVERIES_STAT_CARRIERS    = "Transportadoras"
DELIVERIES_STAT_CARRIERS_SUB = "no período"
DELIVERIES_SECTION_PENDENT  = "Pagamentos pendentes"
DELIVERIES_SECTION_CARRIERS = "Por transportadora"
DELIVERIES_COLUMN_NUMBER    = "Nº pedido"
DELIVERIES_COLUMN_NAME      = "Nome"
DELIVERIES_COLUMN_CARRIER   = "Transportadora"
DELIVERIES_COLUMN_PHONE     = "Contato"
DELIVERIES_COLUMN_AMOUNT    = "Valor pendente"
DELIVERIES_NO_PENDENT       = "Sem nenhuma pendência"
DELIVERIES_SAVE_FILENAME    = "resumo-entregas_{date}.txt"
