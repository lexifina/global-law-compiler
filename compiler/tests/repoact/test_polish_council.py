"""The annexes are numbered independently of the adopted paragraphs."""
import pytest
from .test_shared_boundaries import _nodes


BODY = ('UCHWAŁA NR I/2/2020\n## § 1.\nZałącznik nr 1 do umowy.\n'
        '## § 2.\nUchwała wchodzi w życie.\n')
CHAIR = 'Wiceprzewodnicząca Rady\nMiejskiej w Radomiu\n'


@pytest.mark.parametrize('labels', [(), ('Załącznik',),
                                    ('Załącznik nr 1', 'Załącznik nr 1a', 'Załącznik nr 2')])
def test_chair_then_forms(labels):
    text = BODY + CHAIR + ''.join(
        tag + ' do uchwały nr I/2/2020\nRady Miejskiej w Radomiu\nWniosek\nZałączniki :\n'
        for tag in labels)
    nodes, stats = _nodes(text, 'l:pl-radom', lang='pl')
    assert stats['provisions'] == 2 and stats['annexes'] == len(labels)
    assert [s for n, s in nodes if n['kind'] == 'furniture'] == [CHAIR.rstrip()]
    assert [n.get('label_raw') for n, s in nodes if n['kind'] == 'annex'] == list(labels)
    assert [s.splitlines()[-1] for n, s in nodes if n['kind'] == 'provision'] == [
        'Załącznik nr 1 do umowy.', 'Uchwała wchodzi w życie.']


def test_adoption_references():
    nn, _ = _nodes(BODY + 'Załącznik nr 1 do uchwały nr I/2/2010\notrzymuje brzmienie.',
                   'l:pl-radom', lang='pl')
    assert not any(n['kind'] in ('annex', 'furniture') for n, _ in nn)
