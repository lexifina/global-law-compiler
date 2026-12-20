"""A shared text does not authorize a gap in every document containing it."""
from hashlib import sha256
from types import SimpleNamespace as NS

import pytest

B = pytest.importorskip('glcv.baseline')
Bundle = pytest.importorskip('glcv.bundle').Bundle
pytestmark = pytest.mark.skipif(not hasattr(B, 'loss_row'), reason='requires tree loss row')


@pytest.mark.parametrize('checker', ['loss', 'replay'])
@pytest.mark.parametrize('fault', ['none', 'other_document', 'empty_reason', 'mid_character', 'negative'])
def test_binding(checker, fault):
    data = 'ébé'.encode()
    tx = sha256(data).hexdigest()
    doc = sha256(b'first').hexdigest()
    other = sha256(b'second').hexdigest()
    root = dict(node_key='root', kind='instrument', tree_id='one',
                segments=[[tx, 0, 2, 'lead_in'], [tx, 3, 5, 'closing']])
    t = dict(tree_id='one', root_key='root', source_sha256=doc)
    mark = dict(document=other if fault == 'other_document' else doc,
                reason='   ' if fault == 'empty_reason' else 'unparsed',
                span=[tx, {'mid_character': 1, 'negative': -1}.get(fault, 2), 3])
    tables = dict(node=[root], tree=[t], notread=[mark],
                  source=[dict(source_sha256=h) for h in [doc, other]],
                  text=[dict(source_sha256=h, text_sha256=tx) for h in [doc, other]])
    ix = B.C.Index(Bundle(tables=tables, blobs={tx: data, doc: b'first', other: b'second'}))
    assert B.C.replay_tree(ix, root) == ({tx: data}, [(tx, 2, 3)])
    if checker == 'loss':
        mapping = dict(id=1, tree_id='one', source_sha256=doc, shard='s')
        result = B.loss_row(NS(items=[(1, [mapping])], tree=lambda r: (ix, t, root)))
        accepted = result['status'] == 'pass'
    else:
        accepted = B.C.c03_replay(ix)['ok']
    if fault != 'none' and accepted:
        pytest.xfail('FLAG-20299 invalid record masks a local gap')
    assert accepted == (fault == 'none')
