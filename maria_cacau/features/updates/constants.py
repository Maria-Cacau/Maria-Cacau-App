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
