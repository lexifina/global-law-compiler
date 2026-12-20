"""A weak page must not silently move text between two known language runs."""
from importlib.util import find_spec
import pytest

pytestmark = pytest.mark.skipif(find_spec("compiler.frontends.un_pdf") is None, reason="requires un_pdf frontend")

@pytest.mark.parametrize('gap', ['Article 3\nScope\n', '1\n'])
def test_uncertain_parallel_gap(gap):
    from compiler.frontends.un_pdf import adapter, extract
    en = 'The parties shall apply this agreement from the first day of the year and the other party.\n'
    fr = "Les parties appliquent cet accord à compter du premier jour de l'année et de la partie.\n"
    pages = ['Article 1\n'+en+'Article 2\n'+en, 'Article premier\n'+fr+'Article 2\n'+fr,
             gap, en+'Article 4\n'+en, fr+'Article 3\n'+fr]
    ex = extract.split(('\f'.join(pages)+'\f').encode())
    parts = adapter.plan(ex['text'],ex['page_map'])
    target = ex['page_map'][3][1]
    hits = [d[1] if k=='provision' else k for k,s,e,d,r in parts if s<=target<e]
    assert hits in ([3], ['unparsed']), hits
