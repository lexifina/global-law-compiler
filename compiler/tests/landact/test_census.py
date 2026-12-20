"""Whole-shard rule 6 combination: no pooling of unrelated bodies or partial sets."""
import gzip
import hashlib
import json

import pytest

from compiler.frontends.common import absorb_census as ac
from compiler.frontends.landact import census


@pytest.mark.parametrize('unit,key', [
    ('l:br-city', 'BR'), ('s:us-il', 'US'), ('2:us', 'US'),
    ('i:cjeu-judgments-cellar', 'EU'), ('i:eu-legislation', 'EU'), ('i:ecb-legal-acts', 'EU'),
    ('i:un-treaties', 'UN'), ('i:unga', 'UN'), ('i:unsc', 'UN'),
    ('i:un-tourism', 'i:un-tourism'), ('i:union-state', 'i:union-state'),
    ('i:asian-development-bank', 'i:asian-development-bank'), ('i:japan-treaty-series', 'JP'),
])
def test_country(unit, key):
    assert census.country(unit) == key


@pytest.mark.parametrize('bad', ['', '??', 'i:', 'i:..', 'x:eu-law', 'l:missing', 'na'])
def test_bad_unit(bad):
    with pytest.raises(ValueError):
        census.country(bad)


@pytest.fixture
def pair(tmp_path):
    gen, report = tmp_path / 'gen', tmp_path / 'scan'
    for i, unit in enumerate(('l:br-city', '2:br')):
        rel = f's{i:02}'
        d = gen / rel
        (d / 'tables').mkdir(parents=True)
        (d / 'blobs').mkdir()
        data = b'Article 1. Text.'
        sha = hashlib.sha256(data).hexdigest()
        (d / 'blobs' / sha).write_bytes(data)
        manifest = dict(commit='pin', shard=i, verdicts={'routes': {'emit': 1}})
        (d / 'manifest.json').write_text(json.dumps(manifest))
        with gzip.open(d / 'tables' / 'node.jsonl.gz', 'wt') as f:
            for k, kind in enumerate(('instrument', 'provision')):
                row = dict(tree_id=f't{i}', node_key=str(k), parent_key='0' if k else None,
                           segments=[[sha, 0, len(data), 0]], kind=kind, ext={'unit': unit})
                print(json.dumps(row), file=f)
        ac.scan(gen, rel, report, 'pin', 'landact', owners='kinds')
    return gen, report


def test_publish(pair, tmp_path):
    gen, report = pair
    out = tmp_path / 'tables'
    census.main([str(gen), str(report), 'pin', '--owners', 'kinds', '--shards', '2',
                 '--trees', '2', '--out', str(out)])
    s = json.loads((out / 'summary.json').read_bytes())
    assert s['countries']['BR']['documents'] == 2 and len(s['units']) == 2
    assert s['owners'] == 'kinds' and s['total']['lost'] == 0
    assert (out / 'countries.tsv').exists() and not (report / 'summary.json').exists()


@pytest.mark.parametrize('bad', ['owners', 'family', 'commit', 'manifest', 'shards', 'trees',
                                 'emit', 'sequence', 'detector_sha256'])
def test_no_mixed_or_incomplete(pair, bad):
    gen, report = pair
    path = report / 's01.json'
    item = json.loads(path.read_bytes())
    m = gen / 's01' / 'manifest.json'
    if bad == 'manifest':
        m.unlink()
    elif bad in {'sequence', 'emit'}:
        altered = json.loads(m.read_bytes())
        if bad == 'sequence':
            altered['shard'] = 2
        else:
            altered['verdicts']['routes']['emit'] = 2
        m.write_text(json.dumps(altered))
        item['manifest_sha256'] = hashlib.sha256(m.read_bytes()).hexdigest()
    elif bad not in ('trees', 'shards'):
        item[bad] = 'own'
    path.write_text(json.dumps(item))
    with pytest.raises(ValueError):
        census.combine(gen, report, 'pin', 'kinds', 2 + (bad == 'shards'), 2 + (bad == 'trees'))


def test_extent_scan(pair, tmp_path):
    gen, _ = pair
    report, out = tmp_path / 'extent', tmp_path / 'combined'
    for rel in ('s00', 's01'):
        ac.scan(gen, rel, report, 'pin', 'landact', owners='extent')
    with pytest.raises(ValueError, match='inconsistent scan'):
        census.combine(gen, report, 'pin', 'own', 2, 2)
    census.main([str(gen), str(report), 'pin', '--owners', 'extent', '--shards', '2',
                 '--trees', '2', '--out', str(out)])
    s = json.loads((out / 'summary.json').read_bytes())
    assert s['owners'] == 'extent'
    assert s['total']['documents'] == 2 and s['total']['lost'] == 0
