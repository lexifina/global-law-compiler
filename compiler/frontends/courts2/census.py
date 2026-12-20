"""Stream the preminted eligible frame through the shared boundary detector.

Run as a module. No store needed: generate the same occurrence rows used in
emit (before content/subtree enrichment); drop after scanning each tree.
Do not treat detector candidates as adjudicated placement errors.
"""
import argparse
from collections import Counter
from functools import cache
import gzip
import hashlib
import json
from multiprocessing import Pool
from pathlib import Path
import subprocess
import time

from compiler.tests.shared import absorb
from . import bulk, common as c, rules_br_tst, rules_hr, rules_tr

RULES = {'br-tst': rules_br_tst, 'hr-vsrh': rules_hr, 'tr-danistay': rules_tr}


def path(stage, court, key):
    if court not in RULES or '/' in key or not key:
        raise ValueError('out of scope')
    p = stage / bulk.rel_path(court, {'decision_id': key})
    for folder in dict.fromkeys([stage, stage / court, p.parent]):
        if folder.is_symlink() or (folder / 'SEALED.md').exists():
            raise ValueError('excluded folder')
    if p.is_symlink():
        raise ValueError('indirect path')
    return p


@cache
def digests(court):
    return c.spec_digests(RULES[court])


def project(court, src, work, expr):
    data = c.text_of(src)
    th = c.K.text_key(data)
    rend = c.K.rendition_key(expr, 'plain_text', [(th, c.RECIPE)])
    tid = c.K.tree_key(work, expr, rend, digests(court))
    us, res = c.segment(data, RULES[court], {'court_id': court})
    nodes, _, _ = c.build_nodes(tid, th, data, us, res['labels'], set(res['breaks']), court)
    return data, nodes


def batches(stage, reg, pin):
    digest = hashlib.sha256()
    n, prev = 0, c.GENESIS
    part = []
    with (reg / 'registry.jsonl.bind.jsonl').open('rb') as f:
        for line in f:
            digest.update(line)
            row = json.loads(line)
            n += 1
            if row['seq'] != n or row['prev'] != prev or row['hash'] != c.bind_hash(prev, row):
                raise ValueError('binding chain')
            prev = row['hash']
            court, key = row['decision'].split('/', 1)
            if court not in RULES:
                raise ValueError('out of scope')
            if part and (part[0][0] != court or len(part) == 2000):
                yield stage, part
                part = []
            part.append((court, key, row['work'], row['expression'], n))
    if digest.hexdigest() != pin['bind_sha256'] or {'seq': n, 'hash': prev} != pin['bind_head']:
        raise ValueError('binding pin')
    if part:
        yield stage, part


def lost(data, nodes):
    """Monotone, non-overlapping byte ranges; gaps must be whitespace."""
    end = 0
    for n in nodes:
        if n['kind'] not in c.LEAF_KINDS:
            continue
        for _, a, b, _ in n['segments']:
            if not end <= a < b <= len(data) or data[end:a].decode().strip():
                return True
            end = b
    return bool(data[end:].decode().strip())


def scan(batch):
    stage, rows = batch
    counts = Counter()
    hits = []
    h = hashlib.sha256()
    for court, key, work, expr, seq in rows:
        src = path(stage, court, key).read_bytes()
        h.update(hashlib.sha256(src).digest())
        data, nodes = project(court, src, work, expr)
        th = nodes[0]['segments'][0][0]
        found = absorb.scan_tree(nodes, {th: data}.__getitem__, 'courts2', str(rows[0][-1]), {th: 'plain_text'})
        counts['documents'] += 1
        missing = lost(data, nodes)
        counts['lost_docs'] += missing
        if missing:
            hits.append(dict(seq=seq, tree_id=nodes[0]['tree_id'], cls='coverage'))
        counts['nodes'] += len(nodes)
        counts['bytes'] += len(src)
        counts['hits'] += len(found)
        counts['hit_docs'] += bool(found)
        counts['high_docs'] += any(x.conf == 'high' for x in found)
        counts['nonclosing_docs'] += any(x.cls != 'signature' for x in found)
        counts['closing_only_docs'] += bool(found) and all(x.cls == 'signature' for x in found)
        counts.update('hits:' + x.conf + ':' + x.cls for x in found)
        hits.extend(dict(seq=seq, tree_id=x.tree_id, node_key=x.node_key, offset=x.offset,
                         cls=x.cls, lang=x.lang, conf=x.conf) for x in found)
    return rows[0][0], rows[0][-1], h.digest(), counts, hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('stage', type=Path)
    ap.add_argument('registry', type=Path)
    ap.add_argument('out', type=Path)
    ap.add_argument('-j', type=int, choices=range(1, 9), default=6)
    args = ap.parse_args()
    if subprocess.check_output(['git', 'status', '--porcelain']):
        raise ValueError('clean clone required')
    commit = subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip()
    pin = json.loads((args.registry / 'premint.json').read_bytes())
    totals = {court: Counter() for court in RULES}
    out = args.out
    out.mkdir()
    sha = hashlib.sha256()
    start = time.time()
    with (out / 'counts.jsonl').open('w') as log, gzip.open(out / 'hits.jsonl.gz', 'wt') as f, Pool(args.j) as pool:
        for court, seq, digest, counts, hits in pool.imap(scan, batches(args.stage, args.registry, pin)):
            sha.update(digest)
            f.writelines(json.dumps(r) + '\n' for r in hits)
            totals[court].update(counts)
            print(json.dumps(dict(court=court, seq=seq, source_digest=digest.hex(), **counts)), file=log, flush=True)
            print(round(time.time() - start), court, totals[court]['documents'], totals[court]['hits'], flush=True)
    countries = {}
    for frame in pin['courts']:
        court = frame['court']
        d = totals[court]
        if d['documents'] != frame['minted']:
            raise ValueError('frame mismatch')
        rates = {k + '_pct': 100 * d[k] / d['documents'] for k in d if k.endswith('_docs')}
        countries[court[:2].upper()] = dict(court=court, **d, **rates, csv_sha256=frame['csv_sha256'],
                                              skipped=frame['skipped'])
    result = dict(commit=commit, detector_sha256=c.sha(Path(absorb.__file__).read_bytes()),
                  bind_sha256=pin['bind_sha256'], documents=pin['bound'], source_digest=sha.hexdigest(),
                  scope='raw candidates, not adjudications; signature only is closing, all other hits take precedence',
                  countries=countries)
    tmp = out / 'summary.tmp'
    tmp.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    tmp.replace(out / 'summary.json')


if __name__ == '__main__':
    main()
