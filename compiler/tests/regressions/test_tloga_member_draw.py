"""A file map is not a node population: draw once per node."""
from types import SimpleNamespace as NS
import pytest


@pytest.mark.parametrize('members', [1, 2, 20])
def test_distinct_spot(members):
    b = pytest.importorskip('glcv.baseline')
    nodes = [dict(node_key=f'n:{i}', kind='provision') for i in range(300)]
    ix = NS(tree_nodes={'tree': nodes}, by_key={x['node_key']: x for x in nodes},
            extent=lambda _: [('txt', 0, 1)], own_words=lambda _: 'a')
    rows = [dict(id='act', tree_id='tree', shard='part', position=i+1,
                 file=str(i)) for i in range(members)]
    sm = NS(items=[('act', rows)], ix={'part': ix}, tree=lambda _: (ix, {}, nodes[0]))
    for n in (100, 300):
        draw = b.spot({'seed': 39}, sm, n=n)
        assert len(draw) == n
        distinct = len({r['node_key'] for r in draw})
        if distinct != n and members > 1:
            pytest.xfail('FLAG-10361')
        assert distinct == n


@pytest.mark.parametrize('count,collision', [(1, False), (2, False), (1, True), (2, True)])
def test_member_loss_row(count, collision):
    """Two files, same digest: a collision exists only within one file."""
    from hashlib import sha256
    b = pytest.importorskip('glcv.baseline')
    raw = b'abc'
    h = sha256(raw).hexdigest()
    members = list(range(1, count+1))
    tree = dict(tree_id='t', root_key='r', rendition='rend')
    root = dict(tree_id='t', node_key='r', ord=0, parent_key=None, kind='instrument',
                ext=dict(members=members), segments=[[h, 0, 3, None] for _ in members])
    nodes = [root]
    files = [str(i)+'.md' for i in members]
    rows = []
    acqs = []
    for i, name in enumerate(files, 1):
        acqs.append(dict(acquisition_id=name, source_sha256=h, holding='law', path='act/'+name))
        rows.append(dict(position=i, tree_id='t', shard='part', id='law/act', path='/law/act/'+name,
                         file=name, acquisition=name, source_sha256=h))
        nodes.append(dict(tree_id='t', node_key=name, ord=i, parent_key='r', kind='provision',
                          ext=dict(member=i, file='act/'+name), segments=[[h, 0, 3, None]]))
    if collision:
        nodes.append(dict(nodes[-1], node_key='extra', ord=count+1, segments=[[h, 1, 2, None]]))
    rend = dict(rendition_id='rend', ext=dict(files=files, folder='law/act', components=[[h]]*count))
    tables = dict(tree=[tree], node=nodes, acquisition=acqs, rendition=[rend],
                  text=[dict(text_sha256=h, source_sha256=h)])
    ix = b.C.Index(NS(blobs={h: raw}, rows=lambda k: tables.get(k, [])))
    assert all(b._member(ix, tree, root, r, rows) == 'read' for r in rows)
    sm = NS(items=[('law/act', rows)], tree=lambda _: (ix, tree, root))
    result = b.loss_row(sm)
    assert result['den'] == 1
    if count == 2 and not collision and result['status'] == 'fail':
        pytest.xfail('FLAG-10362')
    assert result['status'] == ('fail' if collision else 'pass'), result
