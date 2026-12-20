"""A disposition may be interrupted by a single printed verification line."""
import pytest
from compiler.frontends.courts2 import common, rules_br_tst as br

PREFIX = 'Este documento pode ser acessado no endereço eletrônico '
URL = 'https://example.invalid/validador'
FOOTER = PREFIX + URL + ' sob código ABC123.'
PANEL = 'ACORDAM os julgadores.'


def parts(post, between):
    raw = ('A C Ó R D Ã O\nVistos, relatados os autos.\nV O T O\nFundamento.\n'
           + post + '\n' + between + '\n' + PANEL).encode()
    us, res = common.segment(raw, br, {'court_id': 'br-tst'})
    assert all(t.encode() == raw[a:b] for a, b, t in us)
    return [(t, sec, kind) for (_, _, t), (sec, kind) in zip(us, res['labels'])]


@pytest.mark.parametrize('post', ['ISTO POSTO', 'ISTO\nPOSTO', 'ISSO POSTO:'])
@pytest.mark.parametrize('between', [FOOTER, PREFIX + URL.replace('https:', 'http:')])
def test_interrupted(post, between):
    assert parts(post, between)[-3:] == [(post, 'operative_part', 'heading'),
                                         (between, 'operative_part', 'note'),
                                         (PANEL, 'operative_part', 'paragraph')]


@pytest.mark.parametrize('between', [PREFIX + 'consultado.', PREFIX + URL + ' Há razões.',
                                     FOOTER + '\nProssegue a análise.', FOOTER + '\n' + FOOTER])
def test_do_not_cross(between):
    labels = parts('ISTO POSTO', between)
    assert ('ISTO POSTO', 'reasoning', 'paragraph') in labels
    assert labels[-1] == (PANEL, 'operative_part', 'paragraph')


def test_inline_code_ends_a_physical_line():
    assert parts('ISTO POSTO', FOOTER)[-2][2] == 'note'
    for prefix in ['ISTO POSTO', 'ISTO\nPOSTO']:
        assert parts(prefix, '  ' + FOOTER)[-3][2] == 'heading'
    raw = ('V O T O\nMotivação no mérito.  ' + FOOTER + '\nISTO POSTO ' + FOOTER + '\n' + PANEL).encode()
    us, r = common.segment(raw, br, {'court_id': 'br-tst'})
    assert [raw[a:b].decode() for a, b, _ in us] == [
        'V O T O', 'Motivação no mérito.', FOOTER, 'ISTO POSTO', FOOTER, PANEL]
    assert r['labels'][2:5] == [('reasoning', 'note'), ('operative_part', 'heading'),
                                ('operative_part', 'note')]
    assert ('ISTO POSTO', 'reasoning', 'paragraph') in parts('ISTO POSTO', 'Cita-se: ' + PREFIX + URL)
