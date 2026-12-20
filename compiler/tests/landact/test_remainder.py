"""Corroborate incongruous lines against their neighbours before splitting."""
import pytest
from compiler.tests.landact.test_display import parts
from compiler.frontends.landact.display import tail


@pytest.mark.parametrize('marker', ['Hoofdstuk II De zorg voor het beheer', 'Paragraaf 2.\n\nAdviestaak',
                                    'Hoofdstuk 2: Instelling en taken', 'Paragraaf 2 Verwerking van gegevens'])
def test_dutch_series(marker):
    text = 'Artikel 1 Begrippen\n\nDe archiefwet 1995\n\n' + marker
    a = text.encode()
    assert tail(a, (0, len(a)), 'Artikel 2 Kwaliteit') == (text.index(marker), len(a))


def test_no_dutch_reference():
    for x in ['Paragraaf 2 is van toepassing.', 'Hoofdstuk 3 van de wet', 'Paragraaf 3 onder b']:
        a = ('Artikel 2.\n\n' + x).encode()
        assert not tail(a, (0, len(a)), 'Artikel 3 Toepassing')


@pytest.mark.parametrize('heading', ['### CAPITULO SEGUNDO. Programación y Contratación',
                                     '### CAPÍTULO TERCERO. De las Inspecciones'])
def test_spanish_marked_chapter(heading):
    p = parts('# Ley\n\n###### ARTICULO 1o.\n\nSerá eficaz.\n\n' + heading + '\n\n###### ARTICULO 2o.\n\nRige.\n')
    assert ('heading', heading) in p


@pytest.mark.parametrize('tail', ['(VETADO)', '(VETADO).', '(Revogado).', '- O mandato será eficaz.'])
def test_ordinal(tail):
    p = parts('# Lei\n\nArt. 1º - O conselho decidirá.\n\nArt. 2º ' + tail + '\n\nArt. 3º - Esta lei entra em vigor.\n')
    assert any(k == 'provision' and x.startswith('Art. 2º') for k, x in p)


def test_parenthesis_reference():
    p = parts('# Lei\n\nArt. 1º O conselho decidirá nos termos do\nArt. 2º (do regulamento).\n\nArt. 3º Esta lei entra em vigor.\n')
    assert not any(k == 'provision' and x.startswith('Art. 2º') for k, x in p)


@pytest.mark.parametrize('close', ['TM. ỦY BAN NHÂN DÂN\nCHỦ TỊCH\nOffice', 'CHỦ TỊCH\nOffice',
                                   'Made this 10th day of September, 2026.\nOffice',
                                   'Dated this 23rd day of December, 2004\nOffice'])
def test_dated_signature(close):
    p = parts('# Law\n\n## § 1.\nAs provided.\n\n## § 2.\nIt applies.\n\n' + close)
    assert ('furniture', close) in p


def test_no_interior_formula():
    p = parts('# Law\n\n## § 1.\nAs provided.\n\n## § 2.\nIt shall read\nMade this 10th day of September, 2026.\nOffice')
    assert not any(k == 'furniture' for k, x in p)


def test_spaced_dash_article_starts_with_determiner():
    from compiler.frontends.landact.adapter import layout
    _, _, _, chunks, _ = layout('# Lei\n\nArt. 1º - O conselho decidirá.\n\nArt. 2º - A decisão é final.\n'
                                 '\nArt. 3º - Esta lei entra em vigor.\n')
    assert [c['path'][0] for c in chunks if c['path'][0].startswith('art:')] == ['art:1', 'art:2', 'art:3']


def test_spanish_tail_before_deep_marker():
    a = '###### ARTICULO 1o.\nLey.\n\n### CAPÍTULO SEGUNDO. De las Inspecciones'.encode()
    assert tail(a, (0, len(a)), '###### ARTICULO 2o.') == (a.index(b'### CAP'), len(a))


@pytest.mark.parametrize('veto', ['(VETADO)', '(Revogado).'])
def test_ordinal_in_longer_series(veto):
    text = '# Lei\n\n' + ''.join('Art. %dº %s\n\n' % (n, veto if n == 7 else 'Este artigo permanece em vigor.')
                                for n in range(1, 9))
    p = parts(text)
    assert any(k == 'provision' and x.startswith('Art. 7º') for k, x in p)
