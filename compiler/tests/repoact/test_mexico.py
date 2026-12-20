"""State consolidations: history lines, forward displays and transitional series."""
import pytest

from .test_shared_boundaries import _nodes


DATE = '(REFORMADO, P.O. 27 DE DICIEMBRE DE 2017)\n'


def parse(text, u='s:mx-agu'):
    rows, _ = _nodes(text, unit=u, lang='es')
    return [(r['kind'], r.get('label_raw'), t.strip()) for r, t in rows]


@pytest.mark.parametrize('label', ['Art. 38.', 'Art. 57.-', 'Art. 7o. A.-',
                                   'Artículo 9°.', 'ARTÍCULO 10 BIS.-', 'Artículo 10 Ter.'])
def test_display(label):
    body = label + ' El Gobierno del Estado.'
    assert parse(DATE + body) == [('note', None, DATE.strip()), ('provision', label, body)]


def test_colima():
    title = 'CAPÍTULO III\nDE LAS FACULTADES DEL CONGRESO DEL ESTADO\n'
    body = 'Artículo 33\nEl Congreso tiene las siguientes facultades.'
    rows = parse(DATE + title + DATE + body, 's:mx-col')
    assert [k for k, _, _ in rows] == ['note', 'heading', 'note', 'provision']
    assert rows[1][2] == title.strip()
    assert rows[-1] == ('provision', 'Artículo 33', body)


def test_trailing_caption():
    heading = 'CAPITULO SEGUNDO\nDe la forma de Gobierno.'
    body = 'Artículo 7.- El Estado es libre.\n'
    rows = parse(body + DATE + heading)
    assert [k for k, _, _ in rows] == ['provision', 'note', 'heading']
    assert rows[0][2] == body.strip() and rows[-1][2] == heading


@pytest.mark.parametrize('pub,prefix,labels', [
    ('P.O. 24 DE JULIO DE 1994.', '', ['PRIMERO.-', 'SEGUNDO.-', 'TERCERO.-']),
    ('G.O. 1 DE ENERO DE 2026.\n[N. DE E. TRANSITORIOS DEL DECRETO]',
     'ARTÍCULO ', ['PRIMERO.-', 'SEGUNDO.-']),
    ('B.O. 3 DE MARZO DE 2016.', '', ['ÚNICO.-']),
])
def test_transitional(pub, prefix, labels):
    text = pub + '\n' + '\n'.join(prefix + l + ' Se ordena su publicación.' for l in labels)
    rows = parse(text)
    assert rows[0][0] == 'note'
    assert [l for k, l, _ in rows if k == 'provision'] == [prefix + l for l in labels]


@pytest.mark.parametrize('body,unit', [
    ('Artículo 33 de la Constitución Política del Estado.', 's:mx-agu'),
    ('“Artículo 33.- Se trata de una cita.”', 's:mx-agu'),
    ('PRIMERO.- Texto.\nTERCERO.- Texto.', 's:mx-agu'),
    ('Art. 57.- El Gobierno del Estado.', 'n:es'),
])
def test_not_new_display(body, unit):
    assert parse(DATE + body, unit) == [('provision', None, (DATE + body).strip())]


def test_ordinal_label_and_compound_title():
    rows = parse(DATE + 'TÍTULO DÉCIMO PRIMERO\nDe los municipios\nArtículo 99. A. Son facultades.')
    assert [k for k, _, _ in rows] == ['note', 'heading', 'provision']
    assert rows[-1][1] == 'Artículo 99. A.'


def test_transitional_restart():
    text = 'P.O. 2 DE ENERO DE 2000.\nPRIMERO: Texto.\nARTICULO PRIMERO:- Otra serie.'
    assert parse(text) == [('provision', None, text)]


def test_transitional_long():
    ordinals = 'Primero Segundo Tercero Cuarto Quinto Sexto Septimo Octavo Noveno Décimo'.split()
    ordinals += ['Décimo Primero', 'Décimo Segundo']
    text = 'P.O. 2 DE ENERO DE 2000.\n' + '\n'.join(i + '. Entra en vigor.' for i in ordinals)
    assert len(parse(text)) == 13
