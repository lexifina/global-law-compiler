"""Recover operative labels from first-article, front and signature member files."""
import pytest

from compiler.frontends.repo_prov import adapter, embedded as E


def parse(text, addr):
    data = ('ñ.\n' + text).encode()
    pieces = E.split_file(data, 4, len(data), adapter._kind([addr]), {'path': [addr]})
    if pieces:
        assert E._covers(data, 4, len(data), pieces)
    return pieces or []


def kinds(pieces):
    return [p['kind'] for p in pieces]


@pytest.mark.parametrize('formula,label', [
    ('Considerando:\nI.—Que las funciones...\nLA DIRECCIÓN, RESUELVE:', 'Artículo 1°'),
    ('DECRETA:', 'Artículo único'),
    ('DECRETA:', 'ARTÖCULO £nico'),
    ('DECRETA:', 'ARTÖCULO 1§'),
])
def test_first_article_member(formula, label):
    text = 'EL CONGRESO\n' + formula + '\n' + label + '.—Apruébase la Convención.'
    a = parse(text, 'art:1')
    assert kinds(a) == ['preamble', 'enacting_words', 'provision']
    assert a[-1]['orig'] and a[-1]['label'] == label
    assert a[-1]['s'] == 4 + text.encode().index(label.encode())


def test_preserve_printed_labels_of_enclosed_convention():
    text = ('CONGRESO\nDECRETA:\nARTÖCULO £nico.-Apru‚base la Convenci¢n\nes como sigue:\n'
            '"Las partes convienen:\nArt¡culo 1§.-Uno\nArt¡culo 2§.-Dos\nArt¡culo 3§.-Tres')
    a = parse(text, 'art:1')
    assert kinds(a) == ['preamble', 'enacting_words', 'provision', 'quote']
    articles = a[-1]['children'][1:]
    assert [p['path'] for p in articles] == [['art:1', 'q1', f'art:{i}'] for i in (1, 2, 3)]
    assert articles[0]['label'] == 'Art¡culo 1§'


def test_commission_agreement_in_promulgation_member():
    text = ('Razglašam Zakon o ratifikaciji\nŠt. 2\nVlada Republike Slovenije in ...\n'
            'Die Regierung der Republik Slowenien\nArtikel 1\nAufgaben.\nArtikel 2\nSitz.\nArtikel 3\nFrist.')
    a = parse(text, 'podpis')
    assert kinds(a) == ['signature', 'quote']
    assert kinds(a[1]['children']) == ['preamble'] + ['provision'] * 3
    assert a[1]['children'][2]['path'] == ['podpis', 'q1', 'art:2']


def test_second_instrument_in_signature_member():
    text = ('# Signatures\nAbidjan, le 3 mars 2007\nACTE§ DES INSTITUTIONS DECRET n" 3\n'
            'LE PRESIDENT DE LA REPUBLIQUE,\nVu la loi, DECRETE:\nArticle premier. - Nominations.')
    a = parse(text, 'sig')
    assert kinds(a) == ['signature', 'quote']
    assert kinds(a[-1]['children']) == ['preamble', 'enacting_words', 'provision']
    assert a[-1]['children'][-1]['label'] == 'Article premier'


def test_first_article_in_front_file():
    a = parse('# Préambule\nArt, 1er, L’article 3 du décret est remplacé ainsi qu’il suit :\nLa compétence.', 'pre')
    assert kinds(a) == ['preamble', 'provision']
    assert a[-1]['label'] == 'Art, 1er' and a[-1]['path'] == ['art:1']


def test_local_law_new_and_amended_labels():
    text = ('LOCAL LAWS\nOF\nTHE CITY OF NEW YORK\nA LOCAL LAW\nTo amend the code.\n'
            'Be it enacted by the Council as follows:\nSection 1. Chapter 8 is amended:\n'
            '§ 21-967.1 Schools.\n§ 2. This local law takes effect immediately.')
    a = parse(text, 'text-text')
    assert kinds(a) == ['preamble', 'enacting_words', 'provision', 'provision']
    assert [p['label'] for p in a[2:]] == ['Section 1.', '§ 2.']
    assert [p['path'] for p in a[2:]] == [['sec:1'], ['sec:2']]


@pytest.mark.parametrize('path', ['pre:0', 'praeambel', 'vistos', 'title:0'])
def test_front_matter_member_keys(path):
    assert adapter._kind([path]) == 'preamble'


@pytest.mark.parametrize('addr,text', [
    ('art:2', 'Artículo 2\nDECRETA:\nArtículo 1°—El servicio.'),
    ('art:1', 'El Congreso\nDECRETA:\nArtículo 11.—Así.'),
    ('art:1', 'Artículo 1°—El texto es:\nDECRETA:\nArtículo 1.—El servicio.'),
    ('text-text', 'Be it enacted by the Council as follows:\nSection 1. A\n§ 3. C'),
    ('sig', '# Signatures\nArticle premier. - Nominations.'),
    ('pre', '# Préambule\nVu Art, 1er, modifié.'),
])
def test_no_new_article(addr, text):
    assert sum(p["kind"] == "provision" for p in parse(text, addr)) <= 1
