"""A publisher designation asserts scope; the catalogue total does not."""
import pytest

from compiler.frontends.repoact import run


@pytest.mark.parametrize('unit,designation', [
    ('n:gr', 'Άρθρο Μόνο'), ('n:gr', 'Άρθρο μόνο'), ('s:it-bz', 'Articolo unico'),
    ('s:be-vlg', '### Enig artikel.'), ('s:be-vlg', '### Enig artikel'),
])
def test_sole_article_stat(unit, designation):
    row = {'stated': None, 'stated_legacy': 4}
    run.publisher_stats(row, unit, ('Title\r\n' + designation + '\r\nText').encode())
    assert row == {'stated': 1, 'stated_basis': 'source', 'stated_legacy': 4}


@pytest.mark.parametrize('unit,text', [
    ('n:gr', 'κατά το Άρθρο μόνο'), ('n:gr', 'Άρθρο μόνο εάν…'),
    ('n:gr', 'Άρθρο μόνο\nΆρθρο δεύτερο'), ('n:gr', 'Άρθρο1\nΆρθρο μόνο'),
    ('s:it-bz', 'Articolo unico\nArt. 2'), ('s:it-bz', 'Articolo unico\nArticolo unico'),
    ('s:it-bz', 'Articolo unico\nArtikel 2'), ('s:it-bz', 'Articolo 1'),
    ('s:be-vlg', 'Enig artikel.'), ('s:be-vlg', '### Art. 1.\n### Enig artikel'),
    ('n:test', 'Articolo unico'),
])
def test_no_inferred_total(unit, text):
    row = {'stated': None, 'stated_legacy': 2}
    run.publisher_stats(row, unit, text.encode())
    assert row == {'stated': None, 'stated_legacy': 2}
