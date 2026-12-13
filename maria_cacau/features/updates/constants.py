"""Valores que definem o comportamento da atualização. Medidas de tela ficam na view que as usa."""

from typing import Final

# Origem das versões
MANIFEST_URL: Final     = 'https://github.com/Maria-Cacau/Maria-Cacau-App/releases/latest/download/latest.json'
ASSET_URL_PREFIX: Final = 'https://github.com/Maria-Cacau/Maria-Cacau-App/releases/download/'

# Rede: (conectar, receber), em segundos
MANIFEST_TIMEOUT: Final = (10, 15)
DOWNLOAD_TIMEOUT: Final = (10, 30)

# Download
DOWNLOAD_CHUNK_SIZE: Final = 64 * 1024  # bytes
PROGRESS_INTERVAL: Final   = 0.1        # segundos entre dois avisos de progresso para a tela

# Tela
FOOTER_FAILURE_LIMIT: Final = 2     # falhas até o rodapé parar de insistir; daí em diante, só Configurações
QUIT_DELAY_MS: Final        = 1500  # tempo para ler a mensagem; o instalador espera até 15 s o app fechar

# Espera pelo que está em andamento
READINESS_INTERVAL_MS: Final = 200  # de quanto em quanto tempo pergunta às features se já pode atualizar
