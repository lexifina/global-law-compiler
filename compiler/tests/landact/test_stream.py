"""A clean hit list is evidence only if both complete inputs were scanned."""
from pathlib import Path
import gzip
import json
from types import SimpleNamespace

import pytest

from compiler.frontends.landact import stream as s
from compiler.tests.shared import absorb
from .test_adapter import KEYLIST


@pytest.fixture
def fixture(tmp_path, monkeypatch):
    unit = 's:fr-test'
    root = '/data/lint/sub/corpora/fr-test'
    mirror = tmp_path / 'stage'
    monkeypatch.setattr(s.run, 'STAGE', str(mirror))
    source = Path(str(mirror) + root) / 'abc.md'
    source.parent.mkdir(parents=True)
    source.write_bytes(KEYLIST)
    meta = {unit: dict(root=root, unit=unit, retrieved_at='2026-12-14T00:00:00Z', line_shim=None)}
    row = [unit+'/abc', unit, 'abc', 'abc.md', '2', '', s.adapter.sha(KEYLIST), root+'/abc.md']
    return meta, row, source


def pair(fixture, detector=absorb, tax=None):
    meta, row, _ = fixture
    return s.pair(row, meta, tax or {}, 'test', 0, detector)


def test_complete_pair(fixture):
    calls = []

    def scan(rows, blob, *args):
        calls.append(rows)
        return absorb.scan_tree(rows, blob, *args)

    info = pair(fixture, SimpleNamespace(scan_tree=scan))
    assert len(calls) == 2 and calls[0] == calls[1] and calls[0] is not calls[1]
    assert info['stats']['route'] == 'emit' and info['stats']['provisions'] == 2
    assert info['physical'] == [] and info['counts']['documents'] == 1
    assert info['source'] == s.adapter.sha(KEYLIST) and len(info['nodes_sha256']) == 64


@pytest.mark.parametrize('fault', ['digest', 'marker', 'identity', 'path', 'profile', 'stage', 'alias'])
def test_before_emit(fixture, fault, monkeypatch):
    _, row, path = fixture
    monkeypatch.setattr(s.run, 'emit_files', lambda *a, **k: pytest.fail('entered parser'))
    if fault == 'digest':
        path.write_bytes(KEYLIST+b' ')
    elif fault == 'marker':
        (path.parent/'SEALED.md').touch()
    elif fault == 'identity':
        row[0] += '-mismatch'
    elif fault == 'path':
        row[3] = 'z.md'
    elif fault == 'stage':
        monkeypatch.setattr(s.run, 'STAGE', '')
    elif fault == 'alias':
        path.rename(path.parent/'other.md')
        path.symlink_to('other.md')
    with pytest.raises(ValueError):
        pair(fixture, tax={row[6]: 'profile'} if fault == 'profile' else {})


def test_renamed_exact_only(fixture, monkeypatch):
    _, row, path = fixture
    new = path.with_name('name-abc.md')
    row[7] = row[7][:-6]+new.name
    path.rename(new)
    monkeypatch.setattr(s.run.paths, 'held_path', lambda *a: pytest.fail('second lookup'))
    with pytest.raises(ValueError):
        pair(fixture)
    new.write_bytes(b'---\nnumber: "abc"\n---\n'+KEYLIST)
    row[6] = s.adapter.sha(new.read_bytes())
    assert pair(fixture)['stats']['route'] == 'emit'


@pytest.mark.parametrize('fault', ['source', 'blob', 'link', 'tree', 'ext', 'truncated', 'method', 'difference'])
def test_incomplete_emission(fixture, fault, monkeypatch):
    emit = s.run.emit_files
    n = 0

    def corrupt(*args, **kwargs):
        nonlocal n
        n += 1
        one, stats = emit(*args, **kwargs)
        if fault == 'source':
            one['text'][0]['source_sha256'] = 'bad'
        elif fault == 'blob':
            one['_blobs'].clear()
        elif fault == 'link':
            one['node'][1]['tree_id'] = 'bad'
        elif fault == 'tree':
            one['tree'] = []
        elif fault == 'ext':
            one['node'][0]['ext']['file'] = 'other'
        elif fault == 'truncated':
            one['node'].pop()
        elif fault == 'method':
            one['text'][0]['method'] = 'other'
        elif fault == 'difference' and n == 2:
            one['node'][1]['label_raw'] = 'changed'
        return one, stats

    monkeypatch.setattr(s.run, 'emit_files', corrupt)
    with pytest.raises(ValueError):
        pair(fixture)


def test_reject_kept(fixture, monkeypatch):
    def fail(*args):
        raise ArithmeticError('input')
    monkeypatch.setattr(s.adapter, 'emit', fail)
    info = pair(fixture)
    assert info['stats']['route'] == 'error' and not info['counts']
    assert info['hits'] is None and info['physical'] is None


def test_detector_asymmetry(fixture):
    replies = iter([[], [absorb.Hit(*(['x']*15))]])
    with pytest.raises(ValueError):
        pair(fixture, SimpleNamespace(scan_tree=lambda *a: next(replies)))


@pytest.fixture
def shard(tmp_path, fixture):
    meta, row, _ = fixture
    root = tmp_path/'frame'
    root.mkdir()
    tax = root/'p7'
    tax.write_bytes(b'other\ta\tb\n')
    (root/'UNITS.json').write_bytes(s.encode({'units': list(meta.values())}))
    tsv = ('\t'.join(row)+'\n').encode()
    file = root/'s7.tsv.gz'
    file.write_bytes(gzip.compress(tsv, mtime=0))
    entry = dict(n=1, kind='direct', sha256=s.owned.digest(file), countries={'FR': 1},
                 tsv_sha256=s.adapter.sha(tsv))
    doc = dict(eligible=dict(n=1, tax_sha256=s.owned.digest(tax), sha256=s.adapter.sha((row[0]+'\n').encode())),
               units_sha256=s.owned.digest(root/'UNITS.json'), shards={'7': entry},
               countries={'FR': dict(direct=1, children=0, gap=0), 'DE': dict(direct=0, children=0, gap=2)})
    (root/'manifest.json').write_bytes(s.encode(doc))
    pins = dict(frame=s.owned.digest(root/'manifest.json'), commit='0'*40, detector='1'*40,
                harness='2'*40, identity='3'*40)
    out = tmp_path/'result'
    out.mkdir()
    return root, pins, tax, out


def test_archive(shard):
    root, pins, tax, out = shard
    first = s.scan(root, pins, tax, 7, out, absorb)
    path = out/'s7'/'records.jsonl.gz'
    assert first['countries']['FR']['documents'] == 1
    assert path.read_bytes()[4:8] == bytes(4)
    assert s.owned.digest(path) == first['sha256']
    assert json.loads(gzip.decompress(path.read_bytes()))['stats']['id'] == 's:fr-test/abc'
    with pytest.raises(ValueError):
        s.scan(root, pins, tax, 7, out, absorb)
    again = out/'again'
    again.mkdir()
    assert first == s.scan(root, pins, tax, 7, again, absorb)
    result = s.combine(root, pins, out)
    assert result['countries']['FR']['ok'] == 1 and result['countries']['DE']['gap'] == 2
    assert result['countries']['DE']['documents'] == 0


@pytest.mark.parametrize('fault', ['file', 'summary', 'pin', 'frame', 'omit', 'reuse', 'forged'])
def test_combine_needs_complete_archive(shard, fault):
    root, pins, tax, out = shard
    if fault != 'omit':
        s.scan(root, pins, tax, 7, out, absorb)
    path = out/'s7'/'records.jsonl.gz'
    summary = path.with_name('summary.json')
    if fault == 'file':
        path.write_bytes(b'')
    elif fault == 'summary':
        info = json.loads(summary.read_bytes())
        info['countries']['FR']['ok'] = 200
        summary.write_bytes(s.encode(info))
    elif fault == 'pin':
        pins['commit'] = '9'*40
    elif fault == 'frame':
        pins['frame'] = 'a'*64
    elif fault == 'reuse':
        (out/'s10').mkdir()
    elif fault == 'forged':
        item = json.loads(gzip.decompress(path.read_bytes()))
        item['source'] = 'x'
        path.write_bytes(gzip.compress(s.encode(item)+b'\n', mtime=0))
        info = json.loads(summary.read_bytes())
        info['sha256'] = s.owned.digest(path)
        summary.write_bytes(s.encode(info))
    with pytest.raises(ValueError):
        s.combine(root, pins, out)


def test_tax_changed_before_scan(shard, monkeypatch):
    root, pins, tax, out = shard
    tax.write_bytes(b'')
    monkeypatch.setattr(s, 'pair', lambda *a: pytest.fail('entered parser'))
    with pytest.raises(ValueError):
        s.scan(root, pins, tax, 7, out, absorb)
    assert not list(out.iterdir())


def test_validator_failure_still_scanned(shard, monkeypatch):
    root, pins, tax, out = shard
    orig = s.run.verify_one
    monkeypatch.setattr(s.run, 'verify_one', lambda *args: dict(orig(*args), validator='fail'))
    s.scan(root, pins, tax, 7, out, absorb)
    result = s.combine(root, pins, out)
    fr = result['countries']['FR']
    assert fr['ok'] == 0 and fr['reject'] == fr['documents'] == 1
    assert result['rejects'] == {'s:fr-test/abc': 'validator'}


def test_distinct_bound_hit(fixture):
    calls = iter([False, True])

    def scan(rows, blob, family, shard, methods):
        if not next(calls):
            return []
        r = rows[0]
        return [absorb.Hit(family, shard, r['tree_id'], 's:fr-test', 'md', r['node_key'],
                           r['kind'], '', 'annex', 'fr', 'high', 'Annexe', next(iter(methods)), 0, '')]

    with pytest.raises(ValueError, match='paired outputs differ'):
        pair(fixture, SimpleNamespace(scan_tree=scan))


def test_wrong_detector_not_executed(tmp_path):
    detector = tmp_path/'absorb.py'
    detector.write_text('raise AssertionError()')
    with pytest.raises(ValueError, match='detector digest'):
        s.load_detector(detector)


@pytest.mark.parametrize('fault', ['dirty', 'wrong', 'harness', 'key', 'identity'])
def test_lock(fault):
    pin = '1'*40
    def git(*args):
        if args[0] == 'status':
            return '?? new.py' if fault == 'dirty' else ''
        if args[-1].startswith('HEAD:'):
            if fault == 'harness' and 'glcv' in args[-1] or fault == 'key' and 'keys.py' in args[-1]:
                return '2'*40
        return pin
    with pytest.raises(ValueError):
        s.lock(git, '2'*40 if fault == 'wrong' else pin, 'a'*64,
               SimpleNamespace(CORE=fault != 'identity', IDS_PIN='3'*40))


def test_harness_version():
    from compiler.frontends.landact import b1
    assert b1.HARNESS == '20f33b948a13beff46975f588c0d5d67dcf5e1f4'


def test_reviewed_detector_pin():
    from compiler.frontends.landact import stream
    assert stream.ABSORB_SHA == '516d766950a65d4d013491dd584bb91c37c7825843b5bd3b718ecd4cc5b335e3'
