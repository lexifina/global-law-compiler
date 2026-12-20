"""Full-store input / eligibility cut must not be named by a profile alone."""
import json
from hashlib import sha256

import pytest

from compiler.frontends.taxast import bundle, review_pin
from .test_bundle import snapshot


def make(tmp, owner=b'one'):
    snap, run = snapshot(tmp)
    gen = tmp / 'gen'
    (tmp / 'map').write_bytes(owner)
    own = {'map_sha256': sha256(owner).hexdigest(), 'signed_off_by': None}
    idx = bundle.build(str(snap), str(run), str(gen), 'c', per_shard=2, ownership=own)
    (gen / 'shards.json').write_text(json.dumps(idx))
    return gen


def pin(gen, **kw):
    return review_pin.check(gen, 'c', gen.parent / 'map', **kw)


def test_stable_cut_and_denominators(tmp_path):
    gen = make(tmp_path / 'a')
    a, lines = pin(gen)
    b, _ = pin(make(tmp_path / 'b'))
    assert a['build_pin'] == b['build_pin']
    assert pin(make(tmp_path / 'd', b'two'))[0]['build_pin'] != a['build_pin']
    totals = a['totals']
    assert (totals['files'], totals['trees'], totals['opaque']) == (4, 3, 1)
    assert totals['native_nodes'] == 15 > totals['provisions'] == 6
    assert totals['rows'] > 15
    assert totals['text_only_blobs'] == 1  # CRLF folded; unique globally, in both shards
    assert len(lines) == 4 and lines[0]['eligible'] is None
    assert all(r['fault_names']['span_missing'] == 1 and r['eligible'] is False for r in lines[1:])
    assert a['pins']['eligible_files_sha256'] == sha256(b'').hexdigest()
    assert a['pins']['ownership']['signed_off_by'] is None


def mutate(path, key, value):
    records = [json.loads(x) for x in path.read_text().splitlines()]
    row = next(r for r in records if r['status'] == 'imported')
    row[key] = value
    path.write_text(''.join(json.dumps(x)+'\n' for x in records))


@pytest.mark.parametrize('damage', ['owner', 'counters', 'eligible', 'stats', 'faults', 'gaps',
                                    'quarantine', 'text', 'source', 'extra', 'missing', 'corrupt',
                                    'mixed', 'duplicate', 'index', 'census'])
def test_do_not_trust_declared_eligibility_or_inventory(tmp_path, damage):
    gen = make(tmp_path)
    s = gen / 's00'
    table = s / 'tables'
    path = s / 'manifest.json'
    m = json.loads(path.read_bytes())
    blob = s / 'blobs' / m['inventory'][0]
    opts = {}
    if damage == 'owner':
        (tmp_path / 'map').write_bytes(b'other')
    elif damage == 'stats':
        mutate(s / 'stats.jsonl', 'nodes', m['nodes'])
    elif damage in ('eligible', 'faults', 'counters', 'gaps'):
        mutate(table / 'tree.jsonl', damage, {'eligible': True, 'faults': 0, 'counters': {},
                                             'gaps': ['gap']}[damage])
    elif damage in ('quarantine', 'source', 'text'):
        (table / (damage + '.jsonl')).write_text('')
    elif damage == 'extra':
        (s / 'blobs' / ('0' * 64)).write_bytes(b'')
    elif damage == 'missing':
        blob.unlink()
    elif damage == 'corrupt':
        blob.write_bytes(b'?')
    elif damage == 'mixed':
        m['pin'] = 'other'
        path.write_text(json.dumps(m))
    elif damage in ('index', 'duplicate'):
        p = gen / 'shards.json'
        entries = json.loads(p.read_bytes())
        p.write_text(json.dumps(entries[:1] if damage == 'index' else entries + entries))
    else:
        opts['census'] = {'pins': {'eligible_files_sha256': 'wrong'}}
    with pytest.raises(ValueError):
        pin(gen, **opts)


def test_match_actual_census(tmp_path):
    from compiler.frontends.taxast import review_census
    gen = make(tmp_path)
    review_census.scan(gen, tmp_path / 'audit', 'c')
    census = json.loads((tmp_path / 'audit/census.json').read_bytes())
    a, _ = pin(gen, census=census)
    assert a['census_checked'] and a['build_pin'] == pin(gen)[0]['build_pin']
    census['all']['native_nodes'] += 1
    with pytest.raises(ValueError, match='census counts'):
        pin(gen, census=census)
