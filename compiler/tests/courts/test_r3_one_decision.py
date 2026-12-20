"""R3: one decision row per decision id; identical bytes under two ids stay two decisions sharing one source
(deduplication only of proven same content, never of decisions); source bindings are read only."""
import os


def _root(tmp_path, monkeypatch, names):
    from compiler.frontends.courts import adapter, inventory
    root = str(tmp_path / 'corpora')
    os.makedirs(os.path.join(root, 'fr-ce', 'text'))
    for k in names:
        with open(os.path.join(root, 'fr-ce', 'text', k + '.txt'), 'wb') as f:
            f.write(b'DECIDE :\n\nArticle 1er : rejet.')
    monkeypatch.setattr(inventory, 'ROOT', root)
    monkeypatch.setattr(adapter.inventory, 'ROOT', root)
    return root


def _row(k):
    return dict(decision_id=k, fetched_at='2026-12-14T00:00:00Z', upstream_license='Licence Ouverte 2.0',
                file='text/%s.txt' % k)


def _snap(root):
    out = {}
    for d, _, fs in os.walk(root):
        for f in fs:
            p = os.path.join(d, f)
            st = os.stat(p)
            out[p] = (st.st_size, st.st_mtime_ns, open(p, 'rb').read())
    return out


def test_repeated_decision_id_is_reported_not_counted_twice(tmp_path, monkeypatch):
    from compiler.frontends.courts import run
    root = _root(tmp_path, monkeypatch, ['c1', 'c2'])
    before = _snap(root)
    b, stats, held = run.build('fr-ce', [_row('c1'), _row('c2'), _row('c1')], 'r')
    assert held['emitted'] == 2 and held['repeated_id'] == 1
    assert sorted(d['decision_id'] for d in b.tables['decision']) == ['fr-ce/c1', 'fr-ce/c2']
    assert [s for s in stats if s.get('error')] == [dict(id='c1', error='repeated decision_id in the court table')]
    # same bytes under two ids: one source row, two decisions (not merged: the ids are not proven the same)
    assert len(b.tables['source']) == 1 and len(b.tables['acquisition']) == 2
    assert _snap(root) == before          # read-only source binding: the held files are untouched
