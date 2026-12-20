"""A shared text blob does not make two validated files one coordinate space."""
from hashlib import sha256
from types import SimpleNamespace as NS

import pytest
from glcv import baseline as b


@pytest.mark.parametrize('mutation', ['basename', 'path', 'partial', 'same', 'alias', 'bool',
                                      'foreign', 'swap', 'acquisition', 'gap', 'cross', 'missing'])
def test_member_occurrence(mutation):
    h = sha256(b'abc').hexdigest()
    files = ['a.md', 'b.md']
    if mutation == 'alias':
        files[1] = files[0]
    root = dict(tree_id='t', node_key='r', ext=dict(members=[1, 2]), segments=[[h, 0, 3]] * 2)
    nodes, rows, acqs = [root], [], []
    for i, name in enumerate(files, 1):
        path = 'act/' + name
        acqs.append(dict(acquisition_id=i, holding='law', path=path, source_sha256=h))
        rows.append(dict(id='law/act', position=i, tree_id='t', acquisition=i,
                         path='/law/' + path, source_sha256=h))
        nodes.append(dict(tree_id='t', node_key=str(i), parent_key='r', segments=[[h, 0, 3]],
                          ext=dict(member=i, file=path if mutation == 'path' else name)))
    if mutation == 'partial':
        nodes[1]['segments'] = [[h, 0, 1]]  # remainder belongs to this file's root
    if mutation == 'same':
        nodes.append(dict(nodes[2], node_key='extra'))
    if mutation == 'bool':
        nodes[1]['ext']['member'] = True
    if mutation == 'foreign':
        nodes[1]['ext']['member'] = 3
    if mutation == 'swap':
        nodes[1]['ext']['file'] = files[1]
    if mutation == 'acquisition':
        rows[0]['acquisition'] = 2
    if mutation == 'gap':
        nodes[2]['segments'] = [[h, 0, 1, 'lead_in'], [h, 2, 3, 'closing']]
    if mutation == 'cross':
        nodes[2]['parent_key'] = '1'
    if mutation == 'missing':
        nodes.pop()
    tree = dict(tree_id='t', root_key='r', rendition='rend')
    rend = dict(rendition_id='rend', ext=dict(folder='law/act', files=files, components=[[h]] * 2))
    tables = dict(tree=[tree], node=nodes, acquisition=acqs, rendition=[rend],
                  text=[dict(text_sha256=h, source_sha256=h)])
    ix = b.C.Index(NS(blobs={h: b'abc'}, rows=lambda k: tables.get(k, [])))
    result = b.loss_row(NS(items=[('law/act', rows)], tree=lambda _: (ix, tree, root)))
    assert result['status'] == ('pass' if mutation in ('basename', 'path', 'partial') else 'fail')
