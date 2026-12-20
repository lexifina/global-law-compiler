from types import SimpleNamespace as NS
import pytest

B = pytest.importorskip("glcv.baseline")
pytestmark = pytest.mark.skipif(not hasattr(B, "loss_row"), reason="requires tree loss row")


@pytest.mark.parametrize('which', ['clean', 'gap', 'overlap', 'marked'])
@pytest.mark.parametrize('count', [1, 10, 11])
def test_zero_lost(monkeypatch, which, count):
    ids = range(2000)
    nodes = {i: dict(node_key=str(i), kind='provision') for i in ids}
    rows = [(i, [dict(id=i, tree_id=i, shard="part", source_sha256="x")]) for i in ids]
    def mappings(name):
        if name == "text":
            return [dict(text_sha256="x", source_sha256="x")]
        if name != "notread":
            return []
        return [dict(document="x", span=("x", 1, 2), reason="layout_unrecognised")] if which == 'marked' else []
    ix = NS(tree_nodes={i: [nodes[i]] for i in ids}, b=NS(rows=mappings, blobs={"x": b"abc"}), text_bytes=lambda _: b"abc",
            own_pieces=lambda _: [('x', 0, 1)])
    if which == 'overlap':
        for i in range(count):
            ix.tree_nodes[i].append(dict(node_key='other' + str(i)))
    def replay(_, root):
        gap = which in ('gap', 'marked') and int(root['node_key']) < count
        return None, [('x', 1, 2)] if gap else []
    monkeypatch.setattr(B.C, 'replay_tree', replay)
    sm = NS(items=rows, tree=lambda r: (ix, r, nodes[r['tree_id']]))
    result = B.loss_row(sm)
    bad = count if which in ('gap', 'overlap') else 0
    assert result['den'] == 2000 and result['exceptions_total'] == bad
    assert result['status'] == ('fail' if bad else 'pass')
