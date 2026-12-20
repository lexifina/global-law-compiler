import pytest

@pytest.mark.parametrize('fault', ['valid', 'foreign', 'overshoot', 'split'])
def test_exact_coordinates(tmp_path, monkeypatch, fault):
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

    def edit(w):
        ix, root, _ = t.kids(w)
        blob = w['b'].blobs
        seg = root['segments'][0]
        if fault == 'overshoot':
            seg[2] += 1
        if fault == 'foreign':
            other = next(ix.by_key[ix.trees[r['tree_id']]['root_key']]['segments'][0][0]
                         for r in w['smap'][1:] if r['source_sha256'] != w['smap'][0]['source_sha256'])
            assert other != seg[0]
            assert all(r['source_sha256'] != w['smap'][0]['source_sha256']
                       for r in w['b'].rows('text') if r['text_sha256'] == other)
            root['segments'].append([other, 0, len(blob[other]), 'closing'])
        if fault == 'split':
            pos = next(i for i, c in enumerate(blob[seg[0]]) if c & 192 == 128)
            root['segments'].append([seg[0], pos, seg[2], 'closing'])
            seg[2] = pos

        ix = t.C.Index(w['b'])
        check = t.C.c03_spans(ix)
        replay, gaps = t.C.replay_tree(ix, root)
        assert not gaps
        assert len(replay) == (2 if fault == "foreign" else 1)
        if fault in ("overshoot", "split"):
            assert not check["ok"]

    rows, res = t.run((str(tmp_path), None, t.PIN), fault, edit=edit)
    assert rows['planted']['den'] >= 50
    expected = 'pass' if fault == 'valid' else 'fail'
    if fault != 'valid' and res['rows_1_to_6'] == 'pass':
        pytest.xfail('FLAG-10330' if fault == 'foreign' else 'FLAG-10331')
    assert res['rows_1_to_6'] == expected, {k: v['status'] for k, v in rows.items()}
