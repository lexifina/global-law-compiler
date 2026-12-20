"""Equal bytes at two member positions are two coordinate spaces, not shared ownership.

Reduced from a sampled act whose members 185 and 198 hold the same 1480 bytes: the member
numbers, lengths and piece boundaries are kept. The fixture is authenticated the way the map
binds a member: rendition files and components, acquisitions, a text row, one map row per member.
"""
import random
from hashlib import sha256
from types import SimpleNamespace as NS

import pytest
from glcv import baseline as b

DATA = b'a' * 1480
H = sha256(DATA).hexdigest()


def example(members=(185, 198), duplicate=None, bound=True):
    tree = dict(tree_id='t', root_key='root', rendition='rend')
    root = dict(node_key='root', tree_id='t', parent_key=None, kind='instrument', ord=0,
                ext={'members': list(members)}, segments=[[H, 0, len(DATA), None] for _ in members])
    nodes, rows, acqs = [root], [], []
    for i, m in enumerate(members, 1):
        path = 'volume/%d.md' % m
        ext = dict(member=m, file=path)
        acqs.append(dict(acquisition_id=m, holding='law', path=path, source_sha256=H))
        rows.append(dict(id='law/volume', position=m, tree_id='t', shard='part', acquisition=m,
                         path='/law/' + path, source_sha256=H))
        nodes.append(dict(tree_id='t', node_key='p%d' % m, parent_key='root', ord=i, kind='provision',
                          ext=ext, segments=[[H, 31, 33, 'between'], [H, 66, 1480, 'closing']]))
        for j, (a, z) in enumerate(((0, 31), (33, 66)), 1):
            nodes.append(dict(tree_id='t', node_key='p%d.h%d' % (m, j), parent_key='p%d' % m, ord=j,
                              kind='heading', ext=ext, segments=[[H, a, z, None]]))
    if duplicate is not None:  # a sibling in the LAST member that intrudes on one piece only
        nodes.append(dict(tree_id='t', node_key='other', parent_key='root', ord=i + 1,
                          kind='provision', ext=ext, segments=[[H, *duplicate, None]]))
    rend = dict(rendition_id='rend', ext=dict(folder='law/volume', files=['%d.md' % m for m in members],
                                              components=[[H] for _ in members]))
    tables = dict(tree=[tree], node=nodes, acquisition=acqs, rendition=[rend],
                  text=[dict(text_sha256=H, source_sha256=H)])
    ix = b.C.Index(NS(blobs={H: DATA}, rows=lambda k: tables.get(k, [])))
    for m in members:
        assert ix.own_pieces(ix.by_key['p%d' % m]) == [(H, 31, 33), (H, 66, 1480)]
    r = {**rows[0], b._BOUND: rows} if bound is True else bound
    return b._lost(ix, tree, root, r), NS(ix=ix, tree=tree, root=root, rows=rows)


def test_one_member():
    assert example((185,))[0] == []


def test_equal_bytes_distinct_paths():
    assert example()[0] == []


def test_duplicate_inside_one_member():
    faults = example((185,), (66, 1480))[0]
    assert any('text in two nodes' in f and 'other' in f and 'p185' in f for f in faults), faults


def test_later_piece_collision_even_with_twin():
    faults = example(duplicate=(1479, 1480))[0]
    assert any('text in two nodes' in f and 'other' in f and 'p198' in f for f in faults), faults
    assert not any('p185' in f for f in faults), faults


@pytest.mark.parametrize('r', [None, {}])
def test_no_map_row(r):
    """No map row authenticates nothing: one member is clean, twins stay one coordinate space."""
    assert example((185,), bound=r)[0] == []
    faults = example(bound=r)[0]
    assert faults and all('text in two nodes' in f for f in faults), faults


@pytest.mark.parametrize('duplicate,status', [(None, 'pass'), ((1479, 1480), 'fail')])
def test_loss_row(duplicate, status):
    f = example(duplicate=duplicate)[1]
    got = b.loss_row(NS(items=[('law/volume', f.rows)], tree=lambda _: (f.ix, f.tree, f.root)))
    assert got['status'] == status, got


def sample(member_rows, ids=('law/volume',)):
    nodes = [dict(tree_id='t', node_key='root', parent_key=None, kind='instrument', ord=0,
                  segments=[[H, 0, len(DATA), None]])]
    nodes += [dict(tree_id='t', node_key='n%03d' % k, parent_key='root', kind='provision', ord=k + 1,
                   segments=[[H, k, k + 1, None]]) for k in range(299)]
    tables = dict(tree=[dict(tree_id='t', root_key='root')], node=nodes)
    ix = b.C.Index(NS(blobs={H: DATA}, rows=lambda k: tables.get(k, [])))
    items = [(i, [dict(id=i, position=p, tree_id='t', shard='part') for p in range(1, member_rows + 1)])
             for i in ids]
    return NS(items=items, ix={'part': ix}, tree=lambda r: (ix, tables['tree'][0], nodes[0]))


@pytest.mark.parametrize('member_rows', [1, 2, 20])
@pytest.mark.parametrize('n', [100, 300])
def test_spot_draws_distinct_nodes(member_rows, n):
    out = b.spot(dict(seed=7), sample(member_rows), n)
    assert len(out) == n == len({x['node_key'] for x in out})


def test_spot_two_ids_one_tree():
    out = b.spot(dict(seed=7), sample(2, ('a', 'b')), 300)
    assert len(out) == 300 == len({x['node_key'] for x in out}) and {x['id'] for x in out} == {'a'}


def test_spot_draw_unchanged_without_repeats():
    sm = sample(1)
    old = sorted((('law/volume', 'part', x['node_key']) for x in sm.ix['part'].tree_nodes['t']), key=str)
    want = [k for _, _, k in random.Random(7).sample(old, 100)]
    assert [x['node_key'] for x in b.spot(dict(seed=7), sm, 100)] == want
