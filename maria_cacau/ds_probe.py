"""Verificação temporária do design system no app empacotado; sai antes de a épica ir para a develop."""

import json
import os
import platform
import sys
from pathlib import Path

from mc_designsystem.components import (
    DSAnimation,
    DSButton,
    DSCollapsibleCard,
    DSIconLabel,
    DSImage,
    DSLabel,
    DSLoading,
    DSNotice,
    DSNoticeLink,
    DSOption,
    DSSelectCTA,
    DSSelectInput,
    DSTextInput,
)
from mc_designsystem.tokens import DSFontFamily, DSIcon, DSIconSize, DSStatusType, load_fonts
from PyQt6.QtCore import QTimer
from PyQt6.QtGui import QColor, QFont, QFontInfo, QImageReader, QMovie, QRawFont
from PyQt6.QtWidgets import QApplication, QGridLayout, QHBoxLayout, QVBoxLayout, QWidget

from maria_cacau import asset

_ANIMATIONS = ('webp', 'gif')
_SHOTS = 6
_INTERVAL = 250
_ICON_COLUMNS = 8
_INK = QColor('#2B1D16')


def run_ds_probe(app: QApplication, folder: str) -> int:
    """Mostra animações, ícones e componentes, grava as imagens e o resultado em `folder` e encerra."""
    target = Path(folder)
    target.mkdir(parents=True, exist_ok=True)
    load_fonts()
    pages = {'icons': _icons_page(), 'components': _components_page()}
    loadings = {name: _loading(name) for name in _ANIMATIONS}
    pages['loading'] = _row(loadings.values())
    for page in pages.values():
        page.show()
    frames = {name: [] for name in _ANIMATIONS}

    def shoot():
        index = len(frames[_ANIMATIONS[0]])
        for name, loading in loadings.items():
            frames[name].append(loading.findChild(QMovie).currentFrameNumber())
        pages['loading'].grab().save(str(target / f'loading-{index}.png'))
        if index + 1 < _SHOTS:
            return
        timer.stop()
        for name in ('icons', 'components'):
            pages[name].grab().save(str(target / f'{name}.png'))
        _search_list(pages['components']).grab().save(str(target / 'search.png'))
        result = json.dumps(_report(frames), indent=2)
        (target / 'result.json').write_text(result, encoding='utf-8')
        app.quit()

    timer = QTimer(app)
    timer.timeout.connect(shoot)
    timer.start(_INTERVAL)
    return app.exec()


def _loading(name: str) -> DSLoading:
    return DSLoading(DSAnimation.from_file(asset(f'loading.{name}')), text=f'Carregando ({name})')


def _row(widgets) -> QWidget:
    page = QWidget()
    layout = QHBoxLayout(page)
    for widget in widgets:
        layout.addWidget(widget)
    return page


def _icons_page() -> QWidget:
    page = QWidget()
    grid = QGridLayout(page)
    for index, icon in enumerate(DSIcon):
        cell = QVBoxLayout()
        cell.addWidget(DSIconLabel(icon, DSIconSize.MD, _INK))
        cell.addWidget(DSLabel(icon.name.lower()))
        grid.addLayout(cell, index // _ICON_COLUMNS, index % _ICON_COLUMNS)
    return page


def _components_page() -> QWidget:
    page = QWidget()
    page.setFixedWidth(560)
    layout = QVBoxLayout(page)
    layout.setSpacing(16)
    warning = DSImage.from_icon(DSIcon.WARNING)
    links = [DSNoticeLink('phone', 'Telefone'), DSNoticeLink('address', 'Endereço')]
    layout.addWidget(DSNotice('Faltam dados do pedido:', warning, DSStatusType.WARNING, links=links))
    layout.addWidget(DSCollapsibleCard('Cliente', DSTextInput('Nome', placeholder='Ex.: Cliente Um')))
    layout.addWidget(DSButton('Salvar pedido'))
    product = DSSelectInput(
        [DSOption('m', 'Pão de mel', code='MEL001', trailing='R$ 9,90')],
        'Produto',
        placeholder='Buscar por nome ou código',
    )
    product.set_searchable(True)
    product.set_footer(lambda _, count: f'{count} produtos encontrados')
    product.set_ctas([DSSelectCTA('add', 'Adicionar produto', always_shown=True)])
    layout.addWidget(product)
    return page


def _search_list(page: QWidget) -> QWidget:
    product = page.findChild(DSSelectInput)
    product.open_popup()
    return product.popup_view()


def _report(frames: dict) -> dict:
    glyphs = QRawFont.fromFont(_font(DSFontFamily.ICON))
    return {
        'compiled': '__compiled__' in globals(),
        'system': platform.platform(),
        'python': sys.version.split()[0],
        'data_folder': os.path.dirname(asset('')),
        'movie_formats': [bytes(name).decode() for name in QMovie.supportedFormats()],
        'image_formats': [bytes(name).decode() for name in QImageReader.supportedImageFormats()],
        'frames': frames,
        'fonts': {family.name: QFontInfo(_font(family)).family() for family in DSFontFamily},
        'icons': len(DSIcon),
        'icons_without_glyph': [icon.name for icon in DSIcon if not glyphs.supportsCharacter(_glyph(icon))],
    }


def _font(family: DSFontFamily) -> QFont:
    return QFont(family.value.name)


def _glyph(icon: DSIcon) -> int:
    return ord(DSImage.from_icon(icon).icon_glyph)
