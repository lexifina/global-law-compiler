"""FR legislative addresses as printed: list joiners (FLAG-40205), code-title end (FLAG-40213),
printed prefixes (FLAG-40215), Unicode hyphens as numeric joiners (FLAG-40196)."""
import pytest
from compiler.frontends.p6courts import cites


def leg(t):
    return [t[a:b] for a, b, _, k, _ in cites.find('fr-cass', t) if k == 'legislation']


@pytest.mark.parametrize('target', [
    'ARTICLES 821,890,892,893,899', 'articles 2,3,4,5 et 6', 'Articles 11 , 12', 'Articles 37\net 38',
    'articles       4,       5    et    6', 'articles 126,127, 135et 137', 'articles 7,11, 12, 19et 21',
    'articles 13,14 ,19,20, 27et 28', 'articles11, 12 et 13', 'articles38 et 39', 'articles 15\n\nà 19',
])
def test_series_whole(target):
    got = leg('Vu : ' + target + '.')
    assert got and got[0].startswith(target), got


@pytest.mark.parametrize('text,want', [
    ('article 5,25 %', 'article 5'), ('article 5,2024 euros', 'article 5'), ('article 5,2e alinéa', 'article 5'),
    ('articles 14 et 15,1a déclaration', 'articles 14 et 15'), ('articles 3 et 4du code', 'articles 3 et 4'),
])
def test_series_controls(text, want):
    assert leg(text) == [want]


@pytest.mark.parametrize('link', [' devenu l’', ', devenu l’', ' ni celles des ', ' et les '])
def test_code_title_stops(link):
    first = 'article L. 372-6 du code des communes'
    second = ('article' if link.endswith('’') else 'articles') + ' L. 2224-11'
    t = first + link + second + ' du même code ;'
    got = cites.find('fr-cass', t)
    assert any(a == len(first + link) and b >= a + len(second) for a, b, *_ in got), got
    assert any(a == 0 and 16 <= b <= len(first) for a, b, *_ in got), got


@pytest.mark.parametrize('token', ['article P.3.3.2', 'article L . 112-3', 'article L. 112-3',
                                   'articles 3sexies et 3septies', 'article 132\u20132', 'article 32\u201111',
                                   'article L. 224\u20113\u20112', 'article R. 224\u20103'])
def test_printed_tokens(token):
    assert leg(token) == [token]


@pytest.mark.parametrize('text,want', [('article p.3', []), ('article P.3', []), ('article 12 \u2013 Les', ['article 12'])])
def test_prefix_controls(text, want):
    assert leg(text) == want
