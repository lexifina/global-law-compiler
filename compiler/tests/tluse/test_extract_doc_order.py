import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "tluse"))
from extract import finish


def _n(k, p, l=None, s=None):
    d = {'k': k, 'p': p, 'l': l, 'o': 0}
    if k == 'provision':
        d['s'] = s
    return d


def test_provisions_sorted_by_first_segment_in_one_blob():
    # file order 3,5,4: the provision inside the division was written last
    nodes = {'r': _n('instrument', None), 'd': _n('division', 'r', 'Part 1'),
             'a3': _n('provision', 'r', '3.', ('b', 30)),
             'a5': _n('provision', 'r', '5.', ('b', 50)),
             'a4': _n('provision', 'd', '4.', ('b', 40))}
    out = finish('t', nodes, ['r', 'd', 'a3', 'a5', 'a4'])
    assert [p[0] for p in out['provs']] == ['3.', '4.', '5.']


def test_multi_blob_tree_keeps_file_order():
    # one file per article: offsets restart in each blob and must not be compared
    nodes = {'r': _n('instrument', None),
             'a1': _n('provision', 'r', '1', ('b1', 9)),
             'a2': _n('provision', 'r', '2', ('b2', 2))}
    out = finish('t', nodes, ['r', 'a1', 'a2'])
    assert [p[0] for p in out['provs']] == ['1', '2']


def test_missing_segment_keeps_file_order():
    nodes = {'r': _n('instrument', None),
             'a2': _n('provision', 'r', '2', ('b', 20)),
             'a1': _n('provision', 'r', '1', None)}
    out = finish('t', nodes, ['r', 'a2', 'a1'])
    assert [p[0] for p in out['provs']] == ['2', '1']
