"""Division owners at an article boundary in the French gazette."""
import pytest


@pytest.mark.parametrize('gap', ['', '## Article\n\n'])
@pytest.mark.xfail(reason='FLAG-10281', raises=AssertionError)
def test_titre_outside_previous_article(gap):
    adapter = pytest.importorskip('compiler.frontends.gazette.adapter')
    from glcv import keys
    unit = '2:fr-jo-r1'
    row = dict(unit=unit, act='acts/1', path='acts/1.md', work='w:' + unit + '/acts/1',
               expression='current', holding=unit, retrieved_from='file:/fixture/test.md',
               release='fixture')
    data = ('# Décret\n\n## Article\n\nArt. 4. - La formation est prévue.\n\n' + gap +
            'TITRE II\n\nLES UNITES DE FORMATION\n\n## Article\n\nArt. 5. - Les unités.\n').encode()
    out = {}
    adapter.emit(out, row, data, keys, 'test')

    def owners(token):
        pos = data.index(token)
        return [n['kind'] for n in out['node'] for _, s, e, _ in n['segments']
                if s <= pos < e and n['kind'] not in ('instrument', 'division')]

    assert owners(b'Art. 4.') == owners(b'Art. 5.') == ['provision']
    assert owners(b'TITRE II') == ['heading']
    assert owners(b'LES UNITES') == ['heading']


@pytest.mark.parametrize('unit,body', [
    ('2:fr-jo-r1', '## Article\n\nArt. 13. - Dépenses.\n\nTITRE II\n\nDISPOSITIONS PERMANENTES\n\n'
                   '## Article\n\nI. - MESURES CONCERNANT LA FISCALITE\n\n## Article\n\nArt. 14. - A. - Fiscalité.'),
    ('2:fr-jo-r2', '## Article\n\nArt. 1. - Objet.\n\n## Article Annexe\n\nA N N E X E\n\nTITRE Ier\n\nFORME\n\nArticle 1er\n\nForme\n\nTexte.\n\nArticle 5\n\nDurée\n\nLa durée est fixée.\n\n'
                   'TITRE II\n\nAPPORTS. - CAPITAL SOCIAL\n\nArticle 6\n\nApports\n\nLes apports sont fixés.'),
])
@pytest.mark.xfail(reason='FLAG-10281', raises=AssertionError)
def test_titre_before_subdivision_or_annex_article(unit, body):
    adapter = pytest.importorskip('compiler.frontends.gazette.adapter')
    from glcv import keys
    row = dict(unit=unit, act='acts/1', path='acts/1.md', work='w:' + unit + '/acts/1',
               expression='current', holding=unit, retrieved_from='file:/fixture/test.md',
               release='fixture')
    data = ('# Texte\n\n' + body + '\n').encode()
    out = {}
    adapter.emit(out, row, data, keys, 'test')
    pos = data.index(b'TITRE II')
    kinds = [n['kind'] for n in out['node'] for _, s, e, _ in n['segments'] if s <= pos < e]
    assert 'heading' in kinds and 'provision' not in kinds
