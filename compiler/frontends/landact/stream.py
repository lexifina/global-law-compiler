"""Pair independently emitted documents and scan both before discarding trees.

Detector leads are not confirmed defects. Keep the complete hit lists, interval
faults and rejects for adjudication, including files with no tree.
"""
from __future__ import annotations

import gzip
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory

from ..common import absorb_census as ac
from . import adapter, census, frame, owned, paths, run


FAMILY = 'glc-f-land-act'


def encode(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()


def _source(row, meta, tax):
    key, unit, act, cp, _, _, expected, fp = row
    if not run.STAGE or key != unit+'/'+act or expected in tax:
        raise ValueError('unbound stage, identity mismatch or profile')
    root = meta[unit]['root']
    path = owned.guard(run.here(root), run.here(fp), direct=True)
    if not path.is_file():
        raise ValueError('missing source')
    raw = path.read_bytes()
    if adapter.sha(raw) != expected:
        raise ValueError('changed source')
    held = str(Path(fp).relative_to(root))
    basis = None
    if held != cp:
        old, new = Path(cp), Path(held)
        head = raw[:16384].decode('utf-8', 'replace')[:4096]
        match = paths._NUM.search(head) if head.startswith('---') else None
        if (old.suffix != '.md' or old.parent != new.parent or not new.name.endswith('-'+old.name)
                or not match or match.group(1).strip() != old.stem):
            raise ValueError('unverified rename')
        basis = 'renamed in the corpus: front matter number %s equals the index file stem' % old.stem
    return raw, held, basis


def _inspect(one, stats, row, held, raw, shard, detector):
    key, unit, act, _, _, _, expected, _ = row
    if len(stats) != 1 or stats[0]['id'] != key or stats[0]['unit'] != unit:
        raise ValueError('unexpected result')
    st = dict(stats[0])
    st.pop('ms', None)
    result = dict(stats=st, source=expected, physical=None, hits=None, counts={})
    if st['route'] == 'error' and not one.get('tree') and not one.get('node'):
        return result
    if st['route'] != 'emit' or any(len(one.get(t, [])) != 1 for t in ('tree', 'text', 'source')):
        raise ValueError('missing or extra detector input')
    tree, text = one['tree'][0], one['text'][0]
    tid = st['tree_id']
    rows = one['node']
    data = adapter.as_text(raw)
    th = adapter.sha(data)
    blobs = one['_blobs']
    if (not tid or tree['tree_id'] != tid or not rows or len(rows) != st['nodes']
            or one['source'][0]['source_sha256'] != expected or blobs.get(expected) != raw
            or text['source_sha256'] != expected or text['text_sha256'] != th
            or blobs.get(th) != data or text['method'] != 'as_received'):
        raise ValueError('source, text or tree mismatch')
    keys = {r['node_key'] for r in rows}
    root = rows[0]
    if (len(keys) != len(rows) or any(r['tree_id'] != tid for r in rows)
            or root['node_key'] != tree['root_key'] or root.get('parent_key') is not None
            or any(r.get('parent_key') not in keys for r in rows[1:])
            or root['ext'] != dict(unit=unit, act=act, file=held)
            or root['segments'] != [[th, 0, len(data), None]]):
        raise ValueError('node mismatch')
    digest = hashlib.sha256(encode(rows)).hexdigest()
    texts = {th: data}
    faults = ac.physical(rows, texts, None, ac.HULLS, 'extent')
    hits = detector.scan_tree(rows, texts.__getitem__, FAMILY, f's{shard:02}', {th: text['method']})
    if any(h.tree_id != tid or h.unit != unit or h.node_key not in keys or h.blob != th for h in hits):
        raise ValueError('unbound detector output')
    counts = ac.count_doc([h.cls for h in hits if h.conf == 'high'],
                          [h.cls for h in hits if h.conf != 'high'], faults)
    result.update(nodes_sha256=digest, text=th, physical=faults, counts=counts,
                  hits=[h._asdict() for h in hits])
    return result


def pair(row, meta, tax, run_id, shard, detector):
    raw, held, basis = _source(row, meta, tax)
    _, unit, act, cp, stated, url, _, _ = row
    todo = [(unit, act, cp, int(stated) if stated else None, url)]

    def once():
        output, stats = run.emit_files(meta, tax, todo, run_id, {}, [],
                                       resolved={(unit, act, cp): (held, basis)})
        return _inspect(output, stats, row, held, raw, shard, detector)

    a = once()
    if a != once():
        raise ValueError('paired outputs differ: '+row[0])
    return a


def _manifest(root, pins):
    src = root/'manifest.json'
    if owned.digest(src) != pins['frame']:
        raise ValueError('changed frame')
    return json.loads(src.read_bytes())


def _summary(path, rows, entry, pins, shard, records, trees):
    stats = []
    by_country = defaultdict(Counter)
    for row, info in zip(rows, records, strict=True):
        st = info['stats']
        if (st['id'], st['unit'], info['source']) != (row[0], row[1], row[6]):
            raise ValueError('record mismatch')
        stats.append(st)
        if st['route'] == 'error' and not info['counts'] and info['hits'] is info['physical'] is None:
            continue
        tid = st.get('tree_id')
        if (st['route'] != 'emit' or not tid or tid in trees or not info.get('nodes_sha256')
                or not isinstance(info['hits'], list) or not isinstance(info['physical'], list)):
            raise ValueError('missing or repeated detector observation')
        trees.add(tid)
        counters = ac.count_doc([h['cls'] for h in info['hits'] if h['conf'] == 'high'],
                                [h['cls'] for h in info['hits'] if h['conf'] != 'high'], info['physical'])
        if dict(counters) != dict(info['counts']):
            raise ValueError('detector totals')
        by_country[census.country(st['unit'])].update(counters)
    summary = frame.reconcile((r[0] for r in rows), stats)
    sizes = {cc: c['ok'] + c['reject'] for cc, c in summary['countries'].items()}
    if sizes != entry['countries'] or sum(sizes.values()) != entry['n']:
        raise ValueError('reconciliation mismatch')
    for cc, c in summary['countries'].items():
        c.update(by_country[cc])
        c.setdefault('documents', 0)
    summary.update(shard=shard, pins=pins, sha256=owned.digest(path), paired=True, owners='extent')
    return summary


def scan(root, pins, tax, shard, out, detector):
    """One immutable report; publish only after the last pair reconciles."""
    dest = out/f's{shard}'
    doc = _manifest(root, pins)
    if dest.exists() or owned.digest(tax) != doc['eligible']['tax_sha256']:
        raise ValueError('existing output or changed profile inventory')
    profiles = run.tax_profiles(tax)
    with TemporaryDirectory(dir=out) as tmp:
        scope, bundle = Path(tmp)/'scope', Path(tmp)/'report'
        rows = frame.extract(root, shard, scope, pins['frame'])
        meta = run.units_meta(scope)
        bundle.mkdir()
        path = bundle/'records.jsonl.gz'
        with path.open('wb') as f, gzip.GzipFile(filename='', fileobj=f, mode='wb',
                                               compresslevel=3, mtime=0) as sink:
            for row in rows:
                record = pair(row, meta, profiles, 'b1-landact', shard, detector)
                sink.write(encode(record)+b'\n')
        with gzip.open(path, 'rb') as stream:
            summary = _summary(path, rows, doc['shards'][str(shard)], pins, shard,
                               map(json.loads, stream), set())
        (bundle/'summary.json').write_bytes(encode(summary)+b'\n')
        bundle.rename(dest)
    return summary


def combine(root, pins, out):
    """Re-read every record, not just summaries. Check disjoint tree and input sets."""
    from .b1 import list_hash
    doc = _manifest(root, pins)
    expected = doc['shards']
    if {p.name for p in out.glob('s[0-9]*')} != {'s'+k for k in expected}:
        raise ValueError('missing or extra shard')
    countries = {cc: Counter(documents=0, ok=0, reject=0, lost=0, serious_high=0,
                             closing_only_high=0, **c) for cc, c in doc['countries'].items()}
    ids, trees, rejects, hashes = set(), set(), {}, {}
    for k, entry in expected.items():
        folder = out/('s'+k)
        path, summary = folder/'records.jsonl.gz', folder/'summary.json'
        if not path.is_file() or not summary.is_file():
            raise ValueError('missing report')
        meta = json.loads(summary.read_bytes())
        if meta['pins'] != pins or meta['sha256'] != owned.digest(path):
            raise ValueError('changed evidence')
        with TemporaryDirectory() as tmp:
            rows = frame.extract(root, int(k), Path(tmp)/'scope', pins['frame'])
        with gzip.open(path, 'rb') as stream:
            checked = _summary(path, rows, entry, pins, int(k), map(json.loads, stream), trees)
        if checked != meta:
            raise ValueError('changed totals')
        for row in rows:
            if row[0] in ids:
                raise ValueError('duplicate input')
            ids.add(row[0])
        for cc, c in meta['countries'].items():
            countries[cc].update(c)
        rejects.update(meta['rejects'])
        hashes[k] = owned.digest(summary)
    if len(ids) != doc['eligible']['n'] or list_hash(sorted(ids)) != doc['eligible']['sha256']:
        raise ValueError('not the eligible set')
    if any(c['ok'] + c['reject'] != c['direct'] + c['children'] for c in countries.values()):
        raise ValueError('country totals')
    return dict(countries=countries, rejects=rejects, paired_trees=len(trees), eligible=len(ids),
                summary_sha256=hashes, pins=pins, adjudicated=False)


DETECTOR = '70e6336204a95e85a5f19b6a06cdd0866e8991ee'
ABSORB_SHA = '516d766950a65d4d013491dd584bb91c37c7825843b5bd3b718ecd4cc5b335e3'


def load_detector(file):
    """Use the reviewed version, not another detector with the same version string."""
    from types import ModuleType
    src = file.read_bytes()
    if hashlib.sha256(src).hexdigest() != ABSORB_SHA:
        raise ValueError('detector digest')
    module = ModuleType('landact_absorb_pin')
    exec(compile(src, str(file), 'exec', dont_inherit=True), module.__dict__)
    return module


def lock(git, commit, frame_sha, keys):
    from .b1 import HARNESS
    if (git('rev-parse', 'HEAD') != commit or git('status', '--porcelain') or not getattr(keys, 'CORE', False)):
        raise ValueError('working tree, commit or identity mode')
    for path, rev in [('compiler/tests/glcv', HARNESS), ('compiler/ids/keys.py', keys.IDS_PIN),
                      ('compiler/ids/canon.py', keys.IDS_PIN), ('compiler/ids/__init__.py', keys.IDS_PIN)]:
        if git('rev-parse', '--verify', f'HEAD:{path}') != git('rev-parse', '--verify', f'{rev}:{path}'):
            raise ValueError('changed dependency: '+path)
    return dict(commit=commit, frame=frame_sha, detector=DETECTOR, detector_sha256=ABSORB_SHA,
                harness=HARNESS, identity=keys.IDS_PIN, engine_core=owned.digest(Path(adapter._core.__file__)))


def main():
    """Run once per shard on staged inputs, then once with --combine on the reports."""
    import argparse
    import subprocess
    parser = argparse.ArgumentParser(description=__doc__)
    for flag in ('commit', 'frame-sha'):
        parser.add_argument('--'+flag, required=True)
    for flag in ('root', 'detector', 'out'):
        parser.add_argument('--'+flag, required=True, type=Path)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument('--shard', type=int)
    action.add_argument('--combine', action='store_true')
    parser.add_argument('--tax', type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[3]

    def git(*argv):
        return subprocess.check_output(['git', '-C', root, *argv], text=True).strip()

    pins = lock(git, args.commit, args.frame_sha, run.keys)
    detector = load_detector(args.detector)
    if args.combine:
        result = combine(args.root, pins, args.out)
    else:
        if not args.tax:
            parser.error('missing --tax')
        result = scan(args.root, pins, args.tax, args.shard, args.out, detector)
    print(encode(result).decode())


if __name__ == '__main__':
    main()
