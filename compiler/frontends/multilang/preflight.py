"""Stream full eligible P9 packs through shared.absorb before submitting B1.

Do not create a generation or write source text. The class rates count distinct
flagged documents, not verified defects; the drilldown contains offsets only.
"""
from collections import Counter, defaultdict
import argparse
import gzip
import hashlib
from itertools import groupby
import json
from multiprocessing import get_context
from pathlib import Path

from . import gen1, b1
from compiler.tests.shared import absorb
from compiler.frontends.common import absorb_census as ac


def detector_hash():
    return hashlib.sha256(Path(absorb.__file__).read_bytes()).hexdigest()


def census_hash():
    return hashlib.sha256(Path(ac.__file__).read_bytes()).hexdigest()


def scan(b, rows, paths, shard):
    """Mirror absorb.scan_shard in memory, in bundle table order."""
    by_tree = {s['tree_id']: s['path'] for s in rows}
    if (len(set(paths)) != len(paths) or len(by_tree) != len(rows)
            or sorted(by_tree.values()) != sorted(paths)):
        raise ValueError('not one tree per path')
    fmt = {r.get('text_sha256', ''): r.get('method') or r.get('extractor') or ''
           for r in b.rows('text')}
    affected = defaultdict(set)
    high = set()
    hits = []
    census = Counter()
    nodes = 0
    family = 'glc-p9-lang'
    for tid, group in groupby(b.rows('node'), lambda r: r.get('tree_id')):
        ns = list(group)
        if tid not in by_tree or ns[0]['ext']['file'] != by_tree.pop(tid):
            raise ValueError('unexpected tree or tree order')
        nodes += len(ns)
        texts = {}
        for sha, a, z, *_ in ns[0]['segments']:
            data = b.blobs[sha]
            if a or z != len(data) or hashlib.sha256(data).hexdigest() != sha:
                raise ValueError('text mismatch')
            texts[sha] = data
        faults = ac.physical(ns, texts)
        levels = defaultdict(set)
        for h in absorb.scan_tree(ns, b.blobs.get, family, shard, fmt):
            hits.append(h)
            levels[h.conf].add(h.cls)
            affected[f'{h.cls}|{h.conf}'].add(tid)
            if h.conf == 'high':
                high.add(tid)
        census.update(ac.count_doc(levels['high'], levels['low'], faults))
    if by_tree:
        raise ValueError('missing nodes')
    return hits, dict(detector=getattr(absorb, 'DETECTOR', 'v2'), family=family, shard=shard, trees=len(paths), nodes=nodes,
                      hits=len(hits), trees_affected_high=len(high),
                      census=dict(census), by_class={k: len(v) for k, v in sorted(affected.items())})


def be_audit(b):
    """Supplement the shared census with BE-specific residual counts.

    Count opening title markers, not article markdown or quoted subheads.
    A printed article and a publisher fragment alone are distinct witnesses.
    """
    from . import labels
    counts = Counter()
    docs = defaultdict(set)
    for n in b.rows('node'):
        if n['kind'] != 'provision':
            continue
        ext = n.get('ext', {})
        src = n.get('label_source', 'missing')
        tag = ext.get('label_from', 'missing')
        code = src + ':' + tag
        categories = ['provision', src, code]
        h, a, z, *_ = n['segments'][0]
        if a == 0 and ext.get('label_key') == 'text' and b.blobs[h][:z].lstrip().startswith(b'#'):
            categories.append('title_in_opening')
        if tag == 'anchor':
            categories.append('anchor')
            if not n.get('label_raw'):
                categories.append('anchor_no_raw')
            else:
                nl = b.blobs[h].find(b'\n', a, z)
                line = b.blobs[h][a:nl if nl >= 0 else z].decode()
                m = labels.ANCHOR.match(line)
                if m and m['n'] == n['label_raw'] and not labels.printed_anchor(line):
                    categories.append('fragment_only')
        counts.update(categories)
        for c in categories:
            docs[c].add(n['tree_id'])
    return dict(nodes=dict(counts), documents={k: len(v) for k, v in docs.items()})


def aggregate(jur, pin, commit, paths, stats):
    n = len(paths)
    if (sum(s['trees'] for s in stats) != n or not n or len(set(paths)) != n
            or len({s['shard'] for s in stats}) != len(stats)):
        raise ValueError('incomplete coverage')
    totals = {k: sum(s[k] for s in stats) for k in ('trees', 'nodes', 'hits', 'trees_affected_high')}
    classes = Counter()
    census = Counter()
    for s in stats:
        census.update(s['census'])
        classes.update(s['by_class'])
    if census['documents'] != n or census['any_high'] != totals['trees_affected_high']:
        raise ValueError('census mismatch')
    rates = ac.verdict(census)
    # The detector counts leads. Only the verifier can accept a country.
    del rates['accept']
    rates['lost_rate'] = census['lost'] / n
    report = dict(census=rates, census_sha256=census_hash(), jurisdiction=jur, pin=pin, commit=commit, shards=len(stats),
                detector='compiler/tests/shared/absorb.py', detector_sha256=detector_hash(),
                detector_version=getattr(absorb, 'DETECTOR', 'v2'),
                eligible_sha256=b1.list_hash(paths), **totals, by_class=dict(classes),
                rate_high=totals['trees_affected_high'] / n,
                rate_by_class={k: v / n for k, v in classes.items()},
                basis='documents flagged / eligible, not adjudicated; classes can overlap')
    if jur == 'BE' and any('designations' in s for s in stats):
        report['designations'] = {}
        for name in ('nodes', 'documents'):
            counter = Counter()
            for s in stats:
                counter.update(s['designations'][name])
            report['designations'][name] = dict(counter)
    return report


def check(rep, summary):
    required = {k: rep[k] for k in ('jurisdiction', 'commit', 'pin', 'eligible_sha256')}
    required.update(detector_version=getattr(absorb, 'DETECTOR', 'v2'),
                    census_sha256=census_hash(), trees=len(rep['eligible']), detector_sha256=detector_hash())
    for k, v in required.items():
        if not v or summary.get(k) != v:
            raise ValueError(f'screen mismatch: {k}')

    c = summary.get('census') or {}
    n = required['trees']
    if (c.get('documents') != n or c.get('lost') != 0 or c.get('lost_rate') != 0
            or any(not isinstance(c.get(k), int) or not 0 <= c[k] <= n for k in ('serious', 'closing_only'))
            or not c['serious'] + c['closing_only'] == summary.get('trees_affected_high') <= n
            or c.get('serious_rate') != c['serious'] / n or c.get('closing_rate') != c['closing_only'] / n):
        raise ValueError('census mismatch or lost text')


def _job(job):
    jur, i, paths, out = job
    shard = 's%02d' % i
    g = gen1._G[jur]
    b, rows = gen1.RB.build(jur, paths, 'gen1-p9-' + jur.lower(), hist=g['hist'],
                            pin=g['pin'], listing=g['listing'])
    hits, stats = scan(b, rows, paths, shard)
    if jur == 'BE':
        stats['designations'] = be_audit(b)
    files = {r['tree_id']: r['path'] for r in rows}
    dest = out / (jur + '-' + shard + '.jsonl.gz')
    tmp = dest.with_suffix('.tmp')
    with gzip.open(tmp, 'wt', encoding='utf-8') as f:
        for h in hits:
            f.write(json.dumps([files[h.tree_id], h.kind, h.offset, h.cls, h.conf, h.node_key]) + '\n')
    tmp.replace(dest)
    stats.update(list_sha256=b1.list_hash(paths), commit=b.manifest['commit'])
    return jur, stats


def arguments(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--procs', type=int, choices=range(1, 9), default=6)
    p.add_argument('--jur', action='append', choices=sorted(gen1.C.JUR))
    return p.parse_args(argv)


def main():
    a = arguments()
    commit = b1.git_head(gen1.RB.ROOT)
    a.out.mkdir(parents=True)
    jobs, eligible, results = [], {}, defaultdict(dict)
    for j in sorted(set(a.jur or gen1.C.JUR)):
        eligible[j], _ = gen1.prepare(j, None)
        jobs.extend((j, i, paths, a.out) for i, paths in enumerate(gen1.shards(eligible[j])))
    with get_context('fork').Pool(a.procs) as pool:
        for j, s in pool.imap_unordered(_job, jobs):
            if s['commit'] != commit or s['shard'] in results[j]:
                raise ValueError('stale or duplicate result')
            results[j][s['shard']] = s
            print(j, s['shard'], s['trees'], s['trees_affected_high'], flush=True)
    for j, i, paths, _ in jobs:
        if results[j]['s%02d' % i]['list_sha256'] != b1.list_hash(paths):
            raise ValueError('wrong shard')
    report = {j: aggregate(j, gen1._G[j]['pin'], commit, el, list(results[j].values()))
              for j, el in eligible.items()}
    b1._w(str(a.out / 'report.json'), json.dumps(report, indent=1, sort_keys=True))


if __name__ == '__main__':
    main()
