"""Guard run boundaries by both the file address and the enacted frame."""
import pytest

from compiler.frontends.repo_prov import embedded as E


def parse(text, addr='text', others=()):
    data = ('ñ.\n' + text).encode()
    chunks = E.split_file(data, 4, len(data), 'provision',
                          {'path': [addr], '_members': {k: v.encode() for k, v in others}}) or []
    if chunks:
        assert E._covers(data, 4, len(data), chunks)
        for p in chunks:
            if p.get('label'):
                assert p['label'].encode() in data[p['s']:p['e']]
    return chunks


def paths(pieces):
    return [p.get('path') for p in pieces if p['kind'] == 'provision']


@pytest.mark.parametrize('formula,label', [
    ('ACUERDAN:', 'Artículo 1º'), ('Decretan:', 'Artículo 1°'), ('DECRETAN:', 'ARTÍCULO 1°'),
    ('Decretan:\nReglamento del Consejo Fiscal.', 'Artículo 1 º'),
    ('DECRETAN\nREGLAMENTO DE\nLA ADMINISTRACIÓN', 'ARTÍCULO 1'),
    ('Decreta:', 'Artículo 1'),
])
def test_member_formula(formula, label):
    text = 'AUTORIDAD\n' + formula + '\n' + label + '. - Alcance.'
    p = parse(text, 'art:1')
    assert p[1]['kind'] == 'enacting_words'
    assert p[-1]['orig'] and p[-1]['label'] == label
    assert p[-1]['s'] == 4 + text.encode().index(label.encode())


@pytest.mark.parametrize('addr,title,labels', [
    ('text-text', 'ПОСТАНОВЛЕНИЕ № 1\nПОСТАНОВИ:', ['§ 1.', '§2.', '§ 3.']),
    ('text-text', 'УКАЗ № 2\nПОСТАНОВЯВАМ:', ['§ 1.', '§ 2.', '§3.']),
    ('as-enacted', 'Kanun M: 1', ['Madde 1 —', 'Madde 2—', 'Madde 3 —']),
    ('as-enacted', 'Resmî Gazete\nKANUN\nKanun No. 2', ['MADDE 1 –', 'MADDE 2 –', 'MADDE 3 –']),
    ('text', '# Legea nr. 1\nLEGE\nParlamentul adoptă prezenta lege.',
     ['Articolul 1.', 'Articolul 2.', 'Articolul 3.']),
    ('text', 'П Р Е Д Л О Г З А К О Н', ['Члан 1.', 'Члан 2.', 'Члан 3.']),
])
def test_ordered_whole(addr, title, labels):
    body = '\nЧлан 4. мења се и гласи:' if 'Члан' in labels[0] else '\nText.'
    p = parse(title + '\n' + '\n'.join(a + body for a in labels), addr)
    prefix = 'par:' if addr == 'text-text' else 'art:'
    assert paths(p) == [[prefix + str(i)] for i in range(1, 4)]
    assert p[0]['kind'] == 'preamble'
    for a, chunk in zip(labels, p[-3:]):
        assert chunk['label'] == a.rstrip(' —–')


def test_single_ratification():
    p = parse('# Legea nr. 2\nLEGE\nParlamentul adoptă prezenta lege.\nArt. 1. – Se ratifică protocolul.')
    assert paths(p) == [['art:1']]
    assert p[-1]['label'] == 'Art. 1.'


def test_nested_ratification():
    p = parse('Члан 1.\nПотврђује се Уговор о раду.\nЧлан 2.\nТекст Уговора гласи:\nУГОВОР\n'
              'Члан 1.\nОпис\nЧлан 2.\nИзнос\nЧлан 3.\nРокови\nЧлан 3.\nОвај закон ступа на снагу.')
    assert paths(p) == [['art:1'], ['art:2'], ['art:3']]
    assert p[2]['kind'] == 'quote'
    assert paths(p[2]['children']) == [['art:2', 'q1', 'art:' + str(i)] for i in range(1, 4)]


@pytest.mark.parametrize('addr,txt', [
    ('text-text', 'ПОСТАНОВЛЕНИЕ № 1\nПОСТАНОВИ:\n§ 1. Х\n§ 3. У'),
    ('text-text', 'УКАЗ № 2\nПОСТАНОВЯВАМ:\n§ 1.\n§ 2.\n§ 1.'),
    ('as-enacted', 'Madde 1 — X\nMadde 2 — Y\nMadde 3 — Z'),
    ('text', 'ПРЕДЛОГ\nЧлан 1.\nЧлан 2.\nЧлан 1.\nЧлан 2.\nЧлан 3.'),
    ('text', 'УГОВОР\nЧлан 1.\nЧлан 2.\nЧлан 3.'),
    ('text', '# Legea nr. 1\nArt. 1. din altă lege'),
    ('art:1', 'TÍTULO\nDecretan:\nArtículo 10.- Objeto.'),
    ('art:1', 'TÍTULO\nDecretan:\nArtículo 2.- Objeto.\nArtículo 1.- Objeto.'),
])
def test_no_unanchored_runs(addr, txt):
    assert not any(p.get('path') or p['kind'] == 'enacting_words' for p in parse(txt, addr))


@pytest.mark.parametrize('body,addr,labels', [
    ('# Article 90. Recurs\nUna norma.\n## Secció tercera\nArticle 91. Denúncia\nUna altra.',
     'art:90', ['Article 90', 'Article 91']),
    ('# Article 1\nObjecte\nÉs una norma.\nArticle 2\nExercici\nUna altra.',
     'art:1', ['Article 1', 'Article 2']),
    ('# § 5.\nТекст.\n§ 6. В Закона.\n§ 7. В Закона.', 'par:5', ['§ 5.', '§ 6.', '§ 7.']),
])
def test_missing_successor(body, addr, labels):
    pieces = [p for p in parse(body, addr) if p['kind'] == 'provision']
    assert [p.get('label') for p in pieces] == labels
    key, n = addr.split(':')
    assert pieces[0]['orig']
    assert paths(pieces)[1:] == [[key + ':' + str(int(n) + i)] for i in range(1, len(labels))]
    assert not any(p.get('path') for p in parse(body, addr, [(key + ':' + str(int(n) + 1), 'Text')]))


@pytest.mark.parametrize('prev', ['', '## II. Fejezet', '## 3.\u2005§ Adat.'])
def test_predecessor_in_next_member(prev):
    text = '## 4.\u2005§ Első mondat.\n## 5. Cím\n5.\u2005§ A rendelet.'
    pieces = parse(text, 'art:5', [('art:4', prev)] if prev else [])
    p = [p for p in pieces if p['kind'] == 'provision']
    assert paths(p) == [['art:4'], None]
    assert [x['label'] for x in p] == ['4.\u2005§', '5.\u2005§']
    assert p[-1]['orig']


@pytest.mark.parametrize('addr,body,other', [
    ('art:1', '# Article 1\nContingut\nArticle 2 of the Act is repealed.\nEnd.', ()),
    ('art:1', '# Article 1\nEs modifica i queda així:\nArticle 2. Títol\nText.', ()),
    ('art:1', '# Article 1\nObjecte\nArticle 3. Títol\nText.', ()),
    ('art:1', '# Article 1\nObjecte\nArticle 2. Títol', ()),
    ('par:3', '# § 3.\nТекст:\n§ 4. В Закона.', ()),
    ('par:3', '# § 3.\nТекст.\n§ 4. В Закона.\n§ 6. В Закона.', ()),
    ('art:4', '## 2. § Elő.\n4. § Utó.', ()),
    ('art:4', '## 3. § Elő.\n4. § Utó.', [('art:3', '## 3. § Más.')]),
])
def test_no_continuation(addr, body, other):
    assert not any(p.get('path') for p in parse(body, addr, other))


@pytest.mark.parametrize('title', ['Decreto Regulamentar n.º 1/90', 'Portaria n.º 2/2014'])
def test_parallel_version(title):
    text = title + '\nde 12 de novembro\nArtigo 1.º\nA.\nArtigo 2.º\nB.\nArtigo 3.º\nC.'
    p = parse(text, 'text', [('art:1', '# Artigo 1.º\n\nA.'), ('art:2', '# Artigo 2.º\nZ.')])
    assert paths(p) == [['art:1'], ['art:2'], ['art:3']]
    assert p[0]['kind'] == 'preamble'
    assert [x.get('count') is False for x in p[1:]] == [True, False, False]
    assert not paths(parse(text.replace('Artigo 3.º', 'Artigo 4.º')))
    assert not paths(parse(text.replace(title, 'Remissões')))
    assert not paths(parse(text.replace('Artigo 3.º', 'Artigo 3.º do Decreto')))
