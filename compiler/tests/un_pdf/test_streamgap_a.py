"""A weak page must not silently move text between two known language runs."""
import pytest

@pytest.mark.parametrize('gap', ['Article 3\nScope\n', '1\n', None])
def test_uncertain_parallel_gap(gap):
    from compiler.frontends.un_pdf import adapter, extract
    en = 'The parties shall apply this agreement from the first day of the year and the other party.\n'
    fr = "Les parties appliquent cet accord à compter du premier jour de l'année et de la partie.\n"
    pages = ['Article 1\n'+en+'Article 2\n'+en, 'Article premier\n'+fr+'Article 2\n'+fr,
             *([gap] if gap else []), en+'Article 4\n'+en, fr+'Article 3\n'+fr]
    ex = extract.split(('\f'.join(pages)+'\f').encode())
    parts = adapter.plan(ex['text'],ex['page_map'])
    target = ex['page_map'][3 if gap else 2][1]
    hits = [d[1] if k=='provision' else k for k,s,e,d,r in parts if s<=target<e]
    assert hits == (['unparsed'] if gap else [2]), hits
    if gap and gap.startswith('Article'):
        start = ex['page_map'][2][1]
        assert [k for k,s,e,d,r in parts if s <= start < e] == ['unparsed']
    assert [(s,e) for _,s,e,_,_ in parts] == [(s,e) for s,e in zip(
        [0]+[p[2] for p in parts[:-1]], [p[1] for p in parts[1:]]+[len(ex['text'])])]
