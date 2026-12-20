"""B1 full-corpus screening: same signal and denominator as the stored shard."""
import pytest

from compiler.frontends.multilang import adapter, run_bundle as rb, b1, preflight as pf
from compiler.tests.shared import absorb


def batch():
    out = {}
    rows = []
    for d in ('1', '2'):
        act = 'arrete/2001/200100000' + d
        path = act + '/text.md'
        body = b'Art. 1. Exemple.'
        if d == '1':
            body += b'\n\nArticle 2. Titre\n\nArticle 3. Texte.'
        tid, st = adapter.emit(out, 'BE', path, body, rb.keys, 'test', act)
        rows.append(dict(st, tree_id=tid))
    blobs = out.pop('_blobs')
    out.pop('_seen', None)
    b = rb.finish(rb.Bundle(tables=out, blobs=blobs))
    # Plant a swallowed pair of articles and retain a clean second tree.
    nodes = b.tables['node']
    root, first = nodes[:2]
    first['segments'] = root['segments']
    b.tables['node'] = [root, first] + [n for n in nodes if n['tree_id'] != root['tree_id']]
    return b, rows, [r['path'] for r in rows]


def test_exact_store_scan(tmp_path):
    b, rows, paths = batch()
    b.save(str(tmp_path))
    hits, stats = absorb.scan_shard(str(tmp_path), 'glc-p9-lang', 's00')
    assert len(hits) >= 2 and stats['trees_affected_high'] == 1 and stats['trees'] == 2
    got, actual = pf.scan(b, rows, paths, 's00')
    census = actual.pop('census')
    assert (got, actual) == (hits, stats)
    stats['census'] = census
    summary = pf.aggregate('BE', 'pin', 'commit', paths, [stats])
    assert summary['rate_high'] == 0.5
    assert summary['census']['serious'] == 1 and summary['census']['lost'] == 0
    assert summary['census']['closing_only'] == 0 and summary['census']['documents'] == 2
    assert 0.5 in summary['rate_by_class'].values()


@pytest.mark.parametrize('fault', ['missing', 'duplicate', 'foreign', 'extra_tree'])
def test_coverage(fault):
    b, rows, paths = batch()
    if fault == 'missing':
        rows.pop()
    elif fault == 'duplicate':
        rows[1]['tree_id'] = rows[0]['tree_id']
    elif fault == 'foreign':
        rows[0]['path'] += 'x'
    else:
        b.tables['node'].append(dict(b.tables['node'][-1], tree_id='extra'))
    with pytest.raises(ValueError):
        pf.scan(b, rows, paths, 's00')


@pytest.mark.parametrize('field', ['commit', 'jurisdiction', 'trees', 'eligible_sha256', 'pin', 'detector_sha256', 'census_sha256'])
def test_no_stale_report(field):
    b, rows, paths = batch()
    _, stats = pf.scan(b, rows, paths, 's00')
    summary = pf.aggregate('BE', 'pin', 'commit', paths, [stats])
    rep = dict(commit='commit', jurisdiction='BE', pin='pin', eligible=paths, eligible_sha256=b1.list_hash(paths))
    pf.check(rep, summary)
    with pytest.raises(ValueError):
        pf.check(rep, dict(summary, **{field: 'stale'}))


def test_census_gap_and_priority(monkeypatch):
    b, rows, paths = batch()
    first = b.tables['node'][1]
    sha, a, z, role = first['segments'][0]
    first['segments'] = [[sha, a + 1, z, role]]
    from types import SimpleNamespace

    def mixed(ns, *_):
        classes = ['signature']
        if ns[0]['tree_id'] == first['tree_id']:
            classes += ['annex', 'signature']
        return [SimpleNamespace(cls=c, conf='high') for c in classes]

    monkeypatch.setattr(absorb, 'scan_tree', mixed)
    _, stats = pf.scan(b, rows, paths, 's00')
    r = pf.aggregate('BE', 'pin', 'commit', paths, [stats])['census']
    assert r['lost'] == r['serious'] == r['closing_only'] == 1
    assert r['serious_rate'] == r['closing_rate'] == 0.5
    assert r['lost_rate'] == 0.5


def test_missing_or_bad_census():
    b, rows, paths = batch()
    _, stats = pf.scan(b, rows, paths, 's00')
    summary = pf.aggregate('BE', 'pin', 'commit', paths, [stats])
    rep = dict(commit='commit', jurisdiction='BE', pin='pin', eligible=paths, eligible_sha256=b1.list_hash(paths))
    for k in ('documents', 'serious', 'lost', 'closing_only', 'serious_rate'):
        with pytest.raises(ValueError):
            pf.check(rep, dict(summary, census=dict(summary['census'], **{k: -1})))
    with pytest.raises(ValueError):
        pf.check(rep, dict(summary, census=dict(summary['census'], lost=1, lost_rate=0.5)))


def test_screen_tag_matches_detector(monkeypatch):
    monkeypatch.setattr(absorb, 'DETECTOR', 'probe', raising=False)
    _, stats = pf.scan(*batch(), 's00')
    assert stats['detector'] == 'probe'
    assert pf.aggregate('BE', 'pin', 'commit', batch()[2], [stats])['detector_version'] == 'probe'


def test_independent_preflight_selection():
    assert pf.arguments(['--out', 'a', '--jur', 'BE']).jur == ['BE']
    assert pf.arguments(['--out', 'a']).jur is None



def test_be_designation_audit():
    b, rows, _ = batch()
    a, c = [n for n in b.tables['node'] if n['kind'] == 'provision']
    for n in (a, c):
        n.update(label_source='counted')
        n.pop('label_raw', None)
    a['ext'].update(label_from='anchor')
    c['ext'].update(label_from='text', label_key='text')
    h, *_ = c['segments'][0]
    b.blobs[h] = b'# Acte\nCorps.'
    audit = pf.be_audit(b)
    assert audit['nodes']['provision'] == 2
    assert audit['documents']['counted:anchor'] == audit['nodes']['counted:text'] == 1
    assert audit['documents']['title_in_opening'] == 1
    assert audit['nodes']['title_in_opening'] == 1
