"""Absorb class: parallel facing pages (English odd, French even). The French run opens at a
damaged first heading ("Article ler", "Article Jer") whose "Article 2" is on the next French
page, after an English page; a Spanish run numbered with degree marks ("ARTICULO 2°")."""
from compiler.frontends.un_pdf import adapter

EN = ('The Contracting Parties shall take all appropriate measures to ensure that the provisions '
      'of this Agreement are applied in their territories and shall inform each other of the '
      'measures taken for this purpose without delay.\n')
FR = ('Les Parties contractantes prennent toutes les mesures appropriées pour que les dispositions '
      'du présent Accord soient appliquées sur leurs territoires et elles se tiennent mutuellement '
      'informées des mesures prises à cette fin dans les meilleurs délais.\n')
ES = ('Las Partes Contratantes adoptarán todas las medidas apropiadas para que las disposiciones '
      'del presente Convenio se apliquen en sus territorios y se informarán mutuamente de las '
      'medidas adoptadas con este fin sin demora.\n')


def plan(*pages):
    data = b''
    offsets = []
    for index, text in enumerate(pages, 1):
        start = len(data)
        data += text.encode()
        offsets.append([index, start, len(data)])
    return data, list(adapter.plan(data, offsets))


def facing(first):
    pages = ['Article 1\n\n' + EN * 6, first + '\n\n' + FR * 6]
    for p in range(1, 4):
        a, b = 2 * p, 2 * p + 1
        pages.append(f'Article {a}\n\n' + EN * 3 + f'\nArticle {b}\n\n' + EN * 3)
        pages.append(f'Article {a}\n\n' + FR * 3 + f'\nArticle {b}\n\n' + FR * 3)
    return pages


def labels(data, rows, word):
    return [(i[1], data[a:b].decode()) for k, a, b, i, _ in rows if k == 'provision'
            and word in data[a:b].decode()]


def test_french_run_opens_on_damaged_first():
    for first in ('Article ler', 'Article Jer', 'Article 1er'):
        data, rows = plan(*facing(first))
        fr = [i[1] for k, a, b, i, _ in rows if k == 'provision' and b'Parties contractantes' in data[a:b]]
        assert len(fr) >= 7, (first, fr)
        for k, a, b, i, _ in rows:
            if k == 'provision':
                text = data[a:b]
                assert not (b'Parties contractantes' in text and b'Contracting Parties' in text), first


def test_degree_marked_numerals():
    text = ''
    for i, mark in enumerate(('1*', '2°', '3 e', '4°', '5º', '6°'), 1):
        text += f'ARTICULO {mark}\n\n' + ES * 2 + '\n'
    data, rows = plan(text)
    prov = [i[1] for k, a, b, i, _ in rows if k == 'provision']
    assert prov == [1, 2, 3, 4, 5, 6], prov


def test_degree_mark_citation_stays():
    text = ''
    for i in range(1, 5):
        text += f'ARTICULO {i}\n\n' + ES + 'ARTICULO 2° del presente Convenio se aplica.\n' * (i == 3) + '\n'
    data, rows = plan(text)
    prov = [i[1] for k, a, b, i, _ in rows if k == 'provision']
    assert prov == [1, 2, 3, 4], prov
