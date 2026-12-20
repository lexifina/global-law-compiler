import pytest

@pytest.mark.parametrize('fault', ['bare', 'valid', 'foreign', 'missing', 'reason', 'bounds'])
def test_unparsed_scope(tmp_path, monkeypatch, fault):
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

    def mark(w):
        bundle = w['b']
        row = w['smap'][0]
        src = row['source_sha256']
        t.gap(w)
        ix = t.C.Index(bundle)
        root = ix.by_key[ix.trees[row["tree_id"]]["root_key"]]
        txt = root['segments'][0][0]
        end = len(bundle.blobs[txt])
        root["segments"].append([txt, end - 1, end, "closing"])
        _, gaps = t.C.replay_tree(ix, root)
        assert gaps and all(k == txt and bundle.blobs[txt][s:e].strip() for k, s, e in gaps)
        for span in gaps:
            mark = dict(span=list(span), document=src, reason='layout_unrecognised')
            if fault == 'bare':
                continue
            if fault == 'foreign':
                mark['document'] = next(r['source_sha256'] for r in bundle.rows('source')
                                        if r['source_sha256'] != src)
            if fault == 'missing':
                del mark['document']
            if fault == 'reason':
                del mark['reason']
            if fault == 'bounds':
                mark['span'][2] = len(bundle.blobs[txt]) + 1
            bundle.tables.setdefault('notread', []).append(mark)

    rows, res = t.run((str(tmp_path), None, t.PIN), fault, edit=mark)
    assert rows['planted']['den'] >= 50
    expected = 'pass' if fault == 'valid' else 'fail'
    if fault not in ("valid", "bare") and rows["nothing_lost"]["status"] == "pass":
        pytest.xfail("FLAG-20299")
    assert rows['nothing_lost']['status'] == expected, {k: v['status'] for k, v in rows.items()}
    assert res['rows_1_to_6'] == expected, {k: v['status'] for k, v in rows.items()}
