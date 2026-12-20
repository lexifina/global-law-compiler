"""Embedded numbering in split files must not manufacture independent articles."""
from _lp_util import build, kind, text


def test_eu_recital_fragment_before_enactment_is_not_an_article():
    fragment = '# Article 9\n(3) of that Regulation No 123/98;\nWhereas the conditions are met,\n'
    enacting = 'HAS ADOPTED THIS DECISION:'
    law = '# Article 9\nThe rules shall enter into force today.'
    out = build({'art-009.md': (fragment + enacting).encode(), 'art-009-2.md': law.encode()}, 2, unit='2:eu')
    assert [text(out, p) for p in kind(out, 'provision')] == [law]
    assert [text(out, p) for p in kind(out, 'note')] == [fragment.strip()]
    assert [text(out, p) for p in kind(out, 'enacting_words')] == [enacting]


def test_eu_amendment_numbering_quoted_articles_and_reference():
    body = ["# Article 31b\nThis provision applies.", '(27) Article 32 is amended as follows:',
            "'Article 32\nNew rules.'", '(28) Articles 41 and 42 are replaced by the following:',
            "'Article 41\nThis shall apply to\nArticle 8 of that Regulation.", "Article 42\nThis too.'"]
    out = build({'art-031-b.md': '\n'.join(body).encode()}, 1, unit='2:eu')
    assert len(kind(out, 'provision')) == 1
    assert [text(out, p) for p in kind(out, 'paragraph')] == body[1:]
    assert [text(out, p) for p in kind(out, 'provision')] == ['\n'.join(body)]


def municipal(name, data):
    out = build({name: data.encode()}, 1, unit='l:cr')
    assert len(kind(out, 'provision')) == 1
    return out


def test_municipal_quoted_divisions_stay_in_the_reform():
    intro = 'MUNICIPALIDAD DE PRUEBA\nSe modifican los artículos:'
    a, b = 'Artículo 3º—Reglas.', 'Artículo 7º—Otra.'
    title = 'TÍTULO III\nDe los bienes\ny su uso'
    out = municipal('articulo-1.md', '\n'.join((intro, a, title, b)))
    assert [text(out, n) for n in kind(out, 'paragraph')] == [a, b]
    assert [text(out, n) for n in kind(out, 'heading')] == [title]


def test_division_does_not_own_recitals():
    intro = ('MUNICIPALIDAD DE PRUEBA\nCAPÍTULO I\nConsiderandos\nQue la ley indica:\n'
             'Artículo 141. Será público.\nArtículo 143. Podrá publicarse.\nPor tanto:')
    next_title = 'CAPÍTULO II\nDisposiciones generales'
    out = municipal('articulo-1.md', intro + '\n' + next_title + '\nArtículo 1. -El presente acto.')
    assert [text(out, n) for n in kind(out, 'preamble')] == [intro]
    assert [text(out, n) for n in kind(out, 'heading', 'structural_heading')] == [next_title]
    assert len([p for p in kind(out, 'note') if text(out, p).startswith('Artículo ')]) == 2


def test_certified_agreement():
    intro = 'MUNICIPALIDAD DE PRUEBA\nCERTIFICACIÓN Nº 1\nSe transcribe:'
    title = 'CAPÍTULO VII\nAcuerdos y mociones'
    body = 'Acuerdo 7º—Del Concejo\nConsiderando:\nSe requiere.'
    out = municipal('articulo-1.md', '\n'.join((intro, title, body)))
    assert [text(out, n) for n in kind(out, 'preamble')] == [intro]
    assert [text(out, n) for n in kind(out, 'heading', 'structural_heading')] == [title]
    assert [text(out, n) for n in kind(out, 'provision')] == [body]


def test_nested_and_repeated_article_numbers():
    for number, intro, first, second in [
            (3, '', 'Artículo 3.1—Uno.', 'Artículo 3.2—Dos.'),
            (9, 'Del retiro.\n', 'Artículo 9°-Uno.', 'Artículo 9°-Dos.')]:
        out = municipal(f'articulo-{number}.md', intro + first + '\n' + second)
        assert [text(out, n) for n in kind(out, 'paragraph')] == [second]


def test_transitory_compilation():
    cuts = ['Artículo 10.-Uno.', 'Artículo 11.-Dos.', 'Artículo 12.-Tres.']
    head = 'SECCIÓN II\nDel procedimiento'
    out = municipal('articulo-2-transitorio.md', '\n'.join(['Transitorio 1: Plazo.', cuts[0], head, *cuts[1:]]))
    assert [text(out, n) for n in kind(out, 'paragraph')] == cuts
    assert [text(out, n) for n in kind(out, 'heading')] == [head]
