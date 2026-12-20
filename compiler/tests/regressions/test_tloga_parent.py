"""Agreement between builds must not legitimise a cross-tree parent."""
import pytest


@pytest.mark.parametrize('fault', ['clean', 'rerun', 'both'])
def test_parent_scope(tmp_path, monkeypatch, fault):
    b = pytest.importorskip('glcv.baseline')
    t = pytest.importorskip('test_baseline')
    keys = pytest.importorskip('compiler.ids.keys')
    orig = t.build

    def fixture():
        z = orig()
        ids = {r['tree_id']: 't:' + b.sha(r['tree_id'].encode()) for r in z.rows('tree')}
        for name in z.tables:
            for r in z.rows(name):
                if r.get('tree_id') in ids:
                    r['tree_id'] = ids[r['tree_id']]
        return z

    monkeypatch.setattr(t, 'build', fixture)
    monkeypatch.setattr(b, 'load_core', lambda *_: keys)

    def move(w):
        ix, root, children = t.kids(w)
        assert t.C.c04_tree(ix)['ok']
        node = children[0]
        path = ix.ord_path(node)[1:]
        other = w['smap'][1]['tree_id']
        assert other != root['tree_id']
        node['parent_key'] = ix.trees[other]['root_key']
        after = t.C.Index(w['b'])
        assert after.ord_path(node)[1:] == path
        assert (node['node_key'], 'parent in another tree') in t.C.c04_tree(after)['examples']

    rows, res = t.run((str(tmp_path), None, t.PIN), fault,
                      edit=move if fault == 'both' else None,
                      edit2=move if fault == 'rerun' else None)
    assert rows['planted']['den'] >= 50
    expected = 'pass' if fault == 'clean' else 'fail'
    assert res['rows_1_to_6'] == expected, {k: v['status'] for k, v in rows.items()}
