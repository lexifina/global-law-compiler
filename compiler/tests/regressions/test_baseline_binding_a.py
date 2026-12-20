"""B1 must bind each sampled input and the second build, not just the key sequence."""
import pytest


@pytest.mark.parametrize('fault', ['clean', 'wrong_commit', 'same_store', 'replace_member', 'shadow'])
def test_b1_independent_build(tmp_path, monkeypatch, fault):
    b = pytest.importorskip('glcv.baseline')
    t = pytest.importorskip('test_baseline')
    keys = pytest.importorskip('compiler.ids.keys')
    # Use the installed core, not the fixture's temporary repository. Only
    # substitute the pin lookup, not any of the six baseline comparisons.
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
    # No repo argument means the three commit existence probes are omitted.
    run = b.run

    def compare(path, again, repo):
        if fault == 'same_store':
            from pathlib import Path
            again = str(Path(path).parent)
        return run(path, again, repo)

    monkeypatch.setattr(b, 'run', compare)

    def replace(w):
        r = w['smap']
        assert r[0]['source_sha256'] != r[-1]['source_sha256']
        r[-1] = dict(r[0], id=r[-1]['id'])

    def wrong(w):
        w['b'].manifest['commit'] = '1' * 40

    def shadow(w):
        # Last-row indexing redirects a sampled leaf outside the sampled tree.
        node = t.leaf(w)
        assert node['parent_key']
        w['b'].rows('node').append(dict(node, tree_id='t:' + '0' * 64))
        assert t.C.Index(w['b']).by_key[node['node_key']]['tree_id'] != node['tree_id']

    rows, res = t.run((str(tmp_path), None, t.PIN), fault,
                      edit=replace if fault == 'replace_member' else None,
                      edit2=wrong if fault == 'wrong_commit' else shadow if fault == 'shadow' else None)
    assert rows['planted']['den'] > 0
    assert res['rows_1_to_6'] == ('pass' if fault == 'clean' else 'fail'), rows
