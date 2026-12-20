"""Preserve the complete French legal locator, including ordinal and letter."""
from compiler.frontends.p6courts import cites
import pytest


@pytest.mark.parametrize('locator', ['article 1er', 'ARTICLE 29K', 'articles 1er et 2'])
def test_locator(locator):
    s = locator + ' du code civil.'
    spans = cites.find('fr-cass', s)
    assert any(a == 0 and b >= len(locator) for a, b, *_ in spans)


@pytest.mark.parametrize('text,end', [
    ('article 175dudit code', len('article 175')),       # glued word: stop at the number, do not absorb it
    ('article 3- objet', len('article 3')),               # a dangling dash is not part of the locator
    ('article 1649 septies F du code général des impôts.', len('article 1649 septies F du code général des impôts')),
    ('article 8-a du', len('article 8-a')),
    ('article 209-I du', len('article 209-I')),
    ('article L.452-3, 2e alinéa, du', len('article L.452-3')),
    ('articles 1er et 3e de la loi', len('articles 1er et 3e')),
    # FLAG-40185: an ordinal joined to a suffix and slash numbers are never cut to a shorter neighbour
    ('article 1erbis du code', len('article 1erbis')),
    ('article 1erTer du code', len('article 1erTer')),
    ('article 1er quater du code', len('article 1er quater')),
    ('article 266 sexies I-6 du code des douanes', len('article 266 sexies I-6 du code des douanes')),
    ('articles L. 1234-9 et L. 1235-1et suivants du code du travail', len('articles L. 1234-9 et L. 1235-1')),   # FLAG-40205: the joined member is kept
])
def test_end_boundary(text, end):
    spans = cites.find('fr-cass', text)
    assert spans and spans[0][0] == 0 and spans[0][1] == end, spans


@pytest.mark.parametrize('number', ['1er/2', '1er bis/2', '1erbis/2', 'L.543/5'])
def test_slash_tail_never_shortened(number):
    # FLAG-40185: either the whole printed number or nothing, never "article 1er" or "article 1"
    t = '« article ' + number + ' ».'
    got = [t[a:b] for a, b, _, k, _ in cites.find('fr-cass', t) if k == 'legislation']
    assert got in ([], ['article ' + number]), got
    assert not any(g.startswith('article ') and len(g) < len('article ' + number) for g in got)
