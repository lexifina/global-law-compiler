"""Inline article numbers between printed neighbouring articles (FLAG-60117)."""
import pytest

from .test_repoact import rec, bundle, all_pass


def _check(gap, title='Poslání přírodní památky', mark='Článek', next_num=3):
    src = (f'### {mark} 1\n\nNázev\n\nPředpis. {gap}\n\n{title}\n\nText.\n\n'
           f'### {mark} {next_num}\n\nÚčinnost\n\nText.\n\n### {mark} 5\n\nZávěr\n')
    b, _ = bundle([(rec('gap', unit='l:cz'), src.encode())])
    all_pass(b)
    return {x['ext']['path'][0]: x for x in b.rows('node') if x['kind'] == 'provision'}, src


@pytest.mark.parametrize('mark', ['Článek', 'Čl.', 'ČLÁNEK'])
def test_number_at_line_end_before_caption(mark):
    # Jihočeský kraj 11/2011: the last two words of (4) are the next article number.
    nodes, s = _check(mark + ' 2', mark=mark)
    art = nodes['art:2']
    assert art['label_raw'] == mark + ' 2'
    assert art['segments'][0][1] == s.encode().index(art['label_raw'].encode())
    assert nodes['art:1']['segments'][-1][2] <= art['segments'][0][1]


@pytest.mark.parametrize('args', [('Viz Článek 2',), ('Článek 2 se mění.',),
                                  ('Článek 2', 'pokračuje text.'), ('Článek 2', 'Název', 'Článek', 4),
                                  ('Článek 2', 'Název', 'Čl.')])
def test_citation_or_no_consecutive_support(args):
    assert 'art:2' not in _check(*args)[0]
