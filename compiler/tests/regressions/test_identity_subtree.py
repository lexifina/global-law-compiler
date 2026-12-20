"""FLAG-20170: distinguish identity/1 subtree preimages from reference keys."""
import pytest
from glcv.bundle import Bundle
from glcv.checks import Index, c04_keys_consistent


def test_core_kind_and_exact_hashes():
    keys = pytest.importorskip('compiler.ids.keys')
    t = 't:' + '0'*64
    ck = keys.content_key('')
    nodes = []
    for i, kind in enumerate(('instrument', 'heading', 'paragraph', 'figure')):
        path = [i] if i else []
        nodes.append(dict(kind=kind, ord=i or 1, tree_id=t, segments=[],
                          parent_key=nodes[0]['node_key'] if i else None,
                          node_key=keys.node_key(t, path), content_key=ck,
                          subtree_key=keys.subtree_key(ck, kind, [], not_read=kind == 'figure')))
    children = [(n['kind'], n['subtree_key']) for n in nodes[1:]]
    nodes[0]['subtree_key'] = keys.subtree_key(ck, 'instrument', children)
    b = Bundle({'key_spec': 'identity/1@6675c9d'}, {'node': list(reversed(nodes))})
    assert c04_keys_consistent(Index(b))['ok']
    nodes[0]['subtree_key'] = keys.subtree_key(ck, 'instrument', children[::-1])
    assert not c04_keys_consistent(Index(b))['ok']
    nodes[0]['subtree_key'] = keys.subtree_key(ck, 'instrument', children)
    nodes[2]['subtree_key'] = nodes[1]['subtree_key']
    assert not c04_keys_consistent(Index(b))['ok']


def test_unique_wrong_core_key():
    keys = pytest.importorskip('compiler.ids.keys')
    t = 't:' + '0'*64
    ck = keys.content_key('wrong')
    node = dict(kind='heading', ord=1, tree_id=t, segments=[], parent_key=None,
                node_key=keys.node_key(t, []), content_key=ck,
                subtree_key=keys.subtree_key(ck, 'heading', []))
    b = Bundle({'key_spec': 'identity/1'}, {'node': [node]})
    assert not c04_keys_consistent(Index(b))['ok']


@pytest.mark.parametrize('nested', [False, True])
@pytest.mark.parametrize('fault', ['rules', 'missing', 'expression', 'work', 'rendition'])
def test_identity_tree_preimage(nested, fault):
    keys = pytest.importorskip('compiler.ids.keys')
    spec = {f: '1' * 64 for f in keys.BUILD_SPEC_FIELDS}
    rend = 'm:' + '2' * 64
    tid = keys.tree_key('w', 'e', rend, spec)
    bs = dict(expression='e', digests=dict(spec, parser='x')) if nested else dict(spec, expression='e')
    tree = dict(tree_id=tid, rendition=rend, build_spec=bs)
    if not nested:
        tree['work'] = 'w'
    b = Bundle({'key_spec': 'identity/1@6675c9d'}, {'tree': [tree], 'rendition': [
        dict(rendition_id=rend, work='w', expression='e')]})
    assert c04_keys_consistent(Index(b))['ok']
    fields = bs['digests'] if nested else bs
    if fault == 'missing':
        del fields['rules']
    elif fault == 'rules':
        fields['rules'] = '0' * 64
    elif fault == 'expression':
        bs['expression'] = 'other'
    else:
        tree[fault] = 'other'
    result = c04_keys_consistent(Index(b))
    assert not result['ok'] and result['num'] == 0


def test_identity_tree_work_namespace():
    """One rendition and rule set can occur in two different works."""
    keys = pytest.importorskip('compiler.ids.keys')
    spec = {f: '1' * 64 for f in keys.BUILD_SPEC_FIELDS}
    rend = 'm:' + '2' * 64
    trees = [dict(tree_id=keys.tree_key(w, 'e', rend, spec), rendition=rend,
                  work=w, build_spec=dict(expression='e', digests=spec))
             for w in ('w1', 'w2')]
    b = Bundle({'key_spec': 'identity/1'}, {'tree': trees})
    assert c04_keys_consistent(Index(b))['ok']
    trees[1]['work'] = trees[0]['work']
    assert not c04_keys_consistent(Index(b))['ok']
