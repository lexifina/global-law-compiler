"""C04: same own text in several kinds on one rooted core tree (20170)."""
import pytest


@pytest.mark.parametrize('alias', [True, False])
def test_siblings_equal_text_core(alias):
    k = pytest.importorskip('compiler.ids.keys')
    checks = pytest.importorskip('glcv.checks')
    from glcv.bundle import Bundle
    tree = 't:' + '4' * 64
    c = k.content_key('')
    root = k.node_key(tree, [])
    leaves = []
    for i, kind in enumerate(['heading', 'paragraph', 'paragraph'], 1):
        leaves.append(dict(tree_id=tree, node_key=k.node_key(tree, [i]),
                           parent_key=root, segments=[], kind=kind, ord=i,
                           content_key=c, subtree_key=k.subtree_key(c, kind, [])))
    if alias:
        leaves[1]['subtree_key'] = leaves[2]['subtree_key'] = leaves[0]['subtree_key']
    kids = [(n['kind'], n['subtree_key']) for n in leaves]
    top = dict(tree_id=tree, node_key=root, parent_key=None, segments=[],
               kind='instrument', ord=1, content_key=c,
               subtree_key=k.subtree_key(c, 'instrument', kids))
    b = Bundle({'key_spec': 'identity/1@6675c9d3df66487db15295d4ee920ee578570330'},
               {'node': [top] + leaves}, {})
    r = checks.c04_keys_consistent(checks.Index(b))
    assert r['ok'] == (not alias), r
