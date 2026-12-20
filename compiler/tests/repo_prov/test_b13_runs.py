"""Multi-article files: require a local frame, not just a citation marker."""
import pytest

from compiler.frontends.repo_prov import embedded as E


def parse(src, path='text', kind='provision'):
    t = src.encode()
    pieces = E.split_file(t, 0, len(t), kind, {'path': [path]})
    if pieces:
        assert E._covers(t, 0, len(t), pieces)
    return pieces


def kinds(pieces):
    return [p['kind'] for p in pieces or ()]


@pytest.mark.parametrize('title,arts', [
    ('П Р Е Д Л О Г', 'Члан 1. Износ\nЧлан 2.\nРокови\nЧлан 3. Текст'),
    ('LEI Nº 450', 'Art. 1º Valor\nArt. 2º Prazo\nArt. 3º Vigência'),
])
def test_complete_run(title, arts):
    p = parse(title + '\n' + arts)
    assert kinds(p) == ['preamble'] + ['provision'] * 3
    assert [a['path'] for a in p[1:]] == [['art:1'], ['art:2'], ['art:3']]


def test_keep_stacked_titles_and_end_formula():
    t = ('REGLAMENTO DE LA COMISIÓN\nTítulo I\nNormas generales\nCapítulo I\nAlcance\n'
         'Artículo 1º—Objeto. Texto\nCapítulo II\nFunciones\nArtículo 2. De los plazos.\nArtículo 3. Obligaciones.')
    p = parse(t, 'art:1')
    assert kinds(p) == ['preamble', 'heading', 'heading', 'provision', 'heading', 'provision', 'provision']
    assert [t.encode()[x['s']:x['e']].decode() for x in p if x['kind'] == 'heading'] == [
        'Título I\nNormas generales', 'Capítulo I\nAlcance', 'Capítulo II\nFunciones']
    assert p[3]['orig'] and p[3]['label'] == 'Artículo 1º'
    q = parse('LEI Nº 4\nArt. 1º Valor\nArt. 2º Vigência\nPalácio Araguaia Governador')
    assert kinds(q) == ['preamble', 'provision', 'provision', 'signature']


@pytest.mark.parametrize('title,body', [
    ('REGULAMENTO DO CONSELHO', 'CAPÍTULO I\nNORMAS\nArt. 1º Texto\nArt. 2º Texto\nArt. 3º Texto'),
    ('2. melléklet a törvényhez', 'CHAPTER I.\nGeneral\nArticle 1\nText\nArticle 2\nB\nArticle 3\nC'),
])
def test_retain_annex_frame(title, body):
    p = parse(title+'\n'+body+'\nIN WITNESS WHEREOF the parties\nANNEX 1.\nA\nANNEX 2.\nB', 'ann:2', 'annex')
    assert kinds(p) == ['annex']
    q = p[0]['children']
    assert kinds(q) == ['heading', 'heading'] + ['provision']*3 + ['signature', 'annex', 'annex']
    assert q[2]['path'] == ['ann:2', 'art:1']


@pytest.mark.parametrize('start,kind,path,frame', [
    ('# Article 8 :\ntexte\nFait à Kinshasa, le 1er mai\nX', 'provision', 'art:8',
     'Décret n° 1\nArticle 1 er :\nA\nArticle 2 :\nB\nArticle 3 :\nC\nFait à Kinshasa'),
    ('Razglašam Zakon\nX', 'signature', 'podpis',
     'Vlada Republike Slovenije in Vlada\nHAVE AGREED AS FOLLOWS:\nARTICLE 1\nA\nARTICLE 2\nB\nARTICLE 3\nC\nDone in duplicate'),
    ('Art. 4º - Comuníquese.\nX', 'provision', 'art:4',
     'CONVENCION SOBRE DERECHOS\nArt. 1° - A\nArt. 2° - B\nArt. 3° - C'),
])
def test_separate_following_instrument(start, kind, path, frame):
    p = parse(start + '\n' + frame, path, kind)
    assert p and p[0]['orig'] and p[-1]['kind'] == 'quote'
    assert kinds(p)[1:-1] == (['signature'] if kind == 'provision' else [])
    q = p[-1]['children']
    assert [x['path'] for x in q if x['kind'] == 'provision'] == [[path, 'q1', f'art:{i}'] for i in (1, 2, 3)]


def test_continuation():
    p = parse('# Art. 2\nA\nArt 3. — B\nCHAPITRE II Construction\nArt. 4. — C', 'art:2')
    assert kinds(p) == ['provision', 'provision', 'heading', 'provision']
    assert p[-1]['path'] == ['art:4']


@pytest.mark.parametrize('t', [
    'ПРЕДЛОГ\nЧлан 1. X\nЧлан 2. Y\nЧлан 1. Z\nЧлан 3. T',
    'LEI Nº 1\nArt. 1º X\nArt. 3º Z\nArt. 4º T',
    'ПРЕДЛОГ\nЧлан 1. X\nЧлан 2. Y\nЧлан 3. Z\nЧлан 3. T',
    'Summary\nArticle 1 of the Act\nArticle 2 of the Act\nArticle 3 of the Act',
])
def test_not_independent_articles(t):
    assert kinds(parse(t)).count("provision") <= 1
