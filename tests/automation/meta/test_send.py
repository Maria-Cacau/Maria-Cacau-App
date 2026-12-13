"""Meta: o envio do pedido.

Cenários:
- MCBDD-62: enviar um pedido pago e completo mostra a data do envio e some com o botão;
- MCBDD-67: duplo clique em Enviar entrega o pedido uma vez só;
- MCBDD-78: durante o envio o campo e o Buscar ficam desativados.
"""

from collections.abc import Callable

import pytest

from maria_cacau.assets import strings
from tests.support.screens.meta import MetaScreen

from ._data import NUMBER_COMPLETE, sent_label


class TestMetaSend:
    @pytest.mark.scenario("MCBDD-62")
    def test_send_shows_date_and_hides_button(self, meta: MetaScreen, meta_events: Callable):
        # Given
        meta.search(NUMBER_COMPLETE)

        # When
        meta.send()

        # Then
        assert meta.notice == strings.META_SENT.format(date=sent_label())
        assert meta.send_label is None
        assert len(meta_events()) == 1

    @pytest.mark.scenario("MCBDD-67")
    def test_double_click_sends_once(self, meta: MetaScreen, meta_events: Callable):
        # Given
        meta.search(NUMBER_COMPLETE)

        # When
        meta.send_double_click()

        # Then
        assert meta.notice == strings.META_SENT.format(date=sent_label())
        assert len(meta_events()) == 1

    @pytest.mark.scenario("MCBDD-78")
    def test_field_and_search_disabled_while_sending(self, meta: MetaScreen):
        # Given
        meta.search(NUMBER_COMPLETE)

        # When
        pending = meta.begin_send()

        # Then
        assert not meta.number_enabled
        assert not meta.can_search

        # When
        meta.finish_send(pending)

        # Then
        assert meta.number_enabled
        assert meta.can_search
