"""A tariff sheet after the publication instruction is not part of it."""
import pytest

from .test_approved_annex import tree


BASE = '''# Regeling

## Section 1

Artikel 1 Toepassing

Dit is het bereik.

## Section 2

Artikel 2 Bekendmaking

Deze verordening wordt bekendgemaakt door plaatsing in het Gemeenteblad.

Delft, 1 maart 2025

de griffier, de voorzitter,

Bekendmaking:

•

door opname in het Gemeenteblad

•

via www.officielebekendmakingen.nl

Tarieventabel behorende bij de Verordening Parkeren 2026

'''


def sheet(n=3):
    return BASE + '\n\n'.join(
        f'Hoofdstuk {k} Type vergunning\n\n|\n\n{k}\n\n|\n\nHet tarief\n\n|\n\n€ 1,00\n\n|'
        for k in range(1, n+1)) + '\n'


@pytest.mark.parametrize('n', [2, 3, 16])
def test_sheet_chapters_have_their_own_tables(n):
    text = sheet(n)
    rows = tree(text, 'l:nl-test')
    data = ('---\ntitle: Orden\n---\n\n' + text).encode()
    def words(row):
        _, a, z, _ = row['segments'][0]
        return data[a:z].decode()
    ann, = [r for r in rows if r['kind'] == 'annex']
    assert ann['label_raw'] == 'Tarieventabel'
    assert [r['label_raw'] for r in rows if r['kind'] == 'provision'] == ['Artikel 1', 'Artikel 2']
    assert words(next(r for r in rows if r.get('label_raw') == 'Artikel 2')).endswith('Gemeenteblad.')
    closing, = [r for r in rows if r['kind'] == 'furniture' and words(r).startswith('Delft,')]
    assert words(closing).endswith('officielebekendmakingen.nl')
    cover, *chapters = [r for r in rows if r['parent_key'] == ann['node_key']]
    assert cover['kind'] == 'heading' and words(cover).startswith('Tarieventabel ')
    assert [r['ext']['step'] for r in chapters] == [f'chap:{k}' for k in range(1, n+1)]
    for k, r in enumerate(chapters, 1):
        head, table = [x for x in rows if x['parent_key'] == r['node_key']]
        assert head['kind'] == 'heading' and words(head) == f'Hoofdstuk {k} Type vergunning'
        assert table['kind'] == 'table' and words(table).startswith(f'|\n\n{k}\n')
        assert words(table).endswith('€ 1,00\n\n|')


@pytest.mark.parametrize('src,bad', [
    ('Delft,', 'Datum:'), ('de griffier, de voorzitter,', 'het bestuur'),
    ('Bekendmaking:', 'Voorbeeld:'), ('Artikel 2 Bekendmaking', 'Artikel 2 Gegevens'),
    ('Tarieventabel behorende bij', 'Zie de Tarieventabel bij'),
    ('Hoofdstuk 2', 'Hoofdstuk 4'), ('Hoofdstuk 3', 'Hoofdstuk 2'),
    ('Hoofdstuk 2 Type vergunning', 'Hoofdstuk 2 is niet van toepassing.'),
    ('|\n\n2\n', '|\n\n8\n'), ('|', 'of'), ('Deze verordening', '“Deze verordening'),
    ('Het tarief', 'Het tarief\n\nBesluit'), ('Het tarief', '## Section 9'),
    ('Het tarief', 'Bijlage 1'), ('Het tarief', 'Artikel 4')])
def test_unproved_sheet_not_promoted(src, bad):
    rows = tree(sheet().replace(src, bad), 'l:nl-test')
    assert not any(r['kind'] == 'table' for r in rows)


def test_not_a_general_table_detector():
    assert not any(r['kind'] == 'table' for r in tree(sheet(), 'l:be-test'))


@pytest.mark.parametrize('tail', ['Ondertekening', '## Toelichting (nota-toelichting)',
                                  'Bijlage', 'Hoofdstuk III', 'Aldus besloten.', 'Artikel 10'])
def test_later_blocks_do_not_become_cells(tail):
    rows = tree(sheet() + '\n' + tail + '\n', 'l:nl-test')
    assert not any(r['kind'] == 'table' for r in rows)


@pytest.mark.parametrize('cc,prefix', [('nl', 'Artikel '), ('br', 'Art. ')])
@pytest.mark.parametrize('eol', ['', '\n', '\n\n'])
def test_terminal_empty_label_stays_on_the_page(cc, prefix, eol):
    from .test_adapter import adapter
    text = f'# Regeling\n\n{prefix}1 Toepassing\n\nInhoud.\n\n{prefix}2{eol}'
    lines, _, _, chunks, _ = adapter.layout('---\ntitle: Orden\n---\n\n' + text, cc)
    assert chunks and all(0 <= c['a'] < c['b'] <= len(lines) for c in chunks)
    tree(text, 'l:' + cc + '-test')
