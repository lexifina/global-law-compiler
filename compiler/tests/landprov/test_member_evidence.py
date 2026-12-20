"""Consecutive page numbers, execution formula suffixes and printed labels."""
import pytest
from _lp_util import build, kind, text


def lv(points):
    files = {f'pt-{n:03d}.md': f'{n}. {body}\n{num}\n'.encode() for n, body, num in points}
    out = build(files, len(files), unit='l:lv-local')
    return [text(out, node) for node in kind(out, 'note', 'printed_counter')]


@pytest.mark.parametrize('shift', [-1, 10])
def test_point_ending_run(shift):
    assert lv([(n, 'Saturs.', n+shift) for n in (11, 12, 13)]) == [str(n+shift) for n in (11, 12, 13)]


def test_run_includes_parenthesis():
    assert lv([(32, 'Noteikumi (2022)', 34), (33, 'Saturs.', 35)]) == ['34', '35']


def test_counter_within_member():
    points = ['17. Saturs.', '23', '18. Saturs.', '24', '19. Saturs.', '25', '20. Saturs.', '26']
    out = build({'pt-017.md': '\n'.join(points).encode()}, 4, unit='l:lv-local')
    assert [text(out, n) for n in kind(out, 'note', 'printed_counter')] == ['23','24','25','26']


def test_terminal_amount_or_isolated_decimal():
    assert lv([(12, 'Summa:', 220), (13, 'Summa:', 221), (14, 'Saturs.', 350)]) == []


@pytest.mark.parametrize('filename,day', [('articulo-7.md', '12'), ('texto.md', '1º'), ('disposiciones-transitorias.md', '08')])
def test_gaceta_execution(filename, day):
    title = 'Artículo 7º—' if filename.startswith('articulo') else ''
    closing = f'San José, {day} de marzo del 2005.—El Presidente.—El Ministro.'
    out = build({filename: (title+'Rige hoy.\n\n'+closing).encode()}, 1, unit='2:cr-gaceta')
    assert [text(out, s) for s in kind(out, 'signature')] == [closing]
    assert [text(out, p) for p in kind(out, 'provision')] == [title+'Rige hoy.']


def test_gaceta_does_not_end_at_internal_date():
    s = 'Artículo 7º—Rige hoy.\nSan José, 12 de marzo del 2005.—El Presidente.\nEl acuerdo se aplica.'
    out = build({'articulo-7.md': s.encode()}, 1, unit='2:cr-gaceta')
    assert not kind(out, 'signature')
    assert text(out, kind(out, 'provision')[0]) == s


@pytest.mark.parametrize('ordinal', ['º', '°', '.º', '.°', '', '. °', '.�'])
def test_article_label_does_not_change_address(ordinal):
    label = 'Artigo 3'+ordinal
    out = build({'art-0003.md': (label+' - Esta lei.').encode()}, 1, unit='s:br-sp')
    node, = kind(out, 'provision')
    assert node['ext']['provision_candidate'] == 'art-0003'
    assert node.get('label_raw') == label and node['label_source'] == 'text'


def test_brazil_reference_is_not_label():
    out = build({'art-0003.md': b'Artigo 3 da lei anterior.'}, 1, unit='s:br-sp')
    assert not kind(out, 'provision')[0].get('label_raw')
