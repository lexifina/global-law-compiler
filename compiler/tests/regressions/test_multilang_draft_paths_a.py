"""70240 control: test pre-bind rows, not the shape of adapter helper calls."""
import json

import pytest


@pytest.mark.parametrize('jur,filename', [('BE', 'texte.md'), ('CH', 'art-1.md')])
def test_draft_path(jur, filename):
    pytest.importorskip('compiler.frontends.multilang')
    keys = pytest.importorskip('compiler.ids.keys')
    from compiler.frontends.multilang import adapter, idkeys

    rows = {}
    adapter.emit(rows, jur, '101/' + filename, b'# Art. 1\n\nTexte.\n', idkeys, 'r', '101')
    tree, = rows['tree']
    rend, = rows['rendition']
    spec = tree['build_spec']
    tid = keys.tree_key(spec['work'], spec['expression'], rend['rendition_id'], spec['digests'])
    assert tree['tree_id'] == tid
    assert tree['root_key'] == keys.node_key(tid, [])
    nodes = json.loads(json.dumps(rows['node']))
    by_id = {n['node_key']: n for n in nodes}
    assert len(nodes) == len(by_id) >= 2
    for node in nodes:
        cursor = node
        steps = []
        while cursor.get('parent_key'):
            steps.append(cursor['ord'])
            cursor = by_id[cursor['parent_key']]
            assert len(steps) < len(nodes)
        assert cursor['node_key'] == tree['root_key']
        assert node['tree_id'] == tid
        assert node['node_key'] == keys.node_key(tid, steps[::-1])
