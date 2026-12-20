"""Read-only fingerprint and eligibility reconciliation for a full tax import.

This diagnostic does not change the storage protocol or re-elect any tree.
The importer used to recompute eligibility must be the one that wrote the cut.
"""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re

from . import bundle, importer


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def validate(shard, inventory):
    t = shard.tables
    files = {r['sha256'] for r in t['tree']}
    held = {r['source_sha256'] for r in t['tree'] if r['source_sha256']}
    texts = {r['text']['text_sha256'] for r in t['tree'] if r['text']}
    require(files | held == {r['source_sha256'] for r in t['source']}, 'source closure')
    require(texts == {r['text_sha256'] for r in t['text']}, 'text closure')
    require(files | held | texts == set(shard.blobs), 'blob closure')
    require(sorted(shard.blobs) == shard.manifest['inventory'], 'inventory mismatch')
    require(all(digest(blob) == k for k, blob in shard.blobs.items()), 'blob sha256')
    for k, values in [('file', files), ('held', held), ('text', texts)]:
        inventory[k].update(values)
    for r in t['tree']:
        if r['text']:
            require(r['text']['source_sha256'] == r['source_sha256'], 'text parent')
    require(shard.digest() == shard.manifest['digest'], 'shard digest')


def ledger(shard):
    """Re-create counts from node rows and reasons from quarantine + tree gaps."""
    stats = {r['id']: r for r in shard.stats}
    require(len(stats) == len(shard.stats), 'duplicate stat')
    counts, faults = defaultdict(Counter), defaultdict(list)
    for r in shard.tables['node']:
        c = counts[r['tree_id']]
        c['rows'] += 1
        c['native_nodes'] += 'seq' in r['ext']['tax']
        c['provisions'] += r['kind'] == 'provision'
    for r in shard.tables['quarantine']:
        faults[r['file']].append((r['id'], r['fault']))
    rows = []
    for r in shard.tables['tree']:
        name, tree, status = r['file'], r['tree_id'], r['status']
        st = stats.pop(name, None)
        require(st and (st['tree_id'], st['status']) == (tree, status), 'tree stat')
        c = counts.pop(tree, Counter())
        q = faults.pop(name, [])
        require((c['rows'], c['native_nodes'], c['provisions'], len(q)) ==
                (st['rows'], st['nodes'], st['provisions'], st['faults']), 'stat counts')
        row = dict(file=name, tree=tree, status=status, upstream=r['sha256'],
                   held=r['source_sha256'], text=(r['text'] or {}).get('text_sha256'),
                   eligible=st['eligible'], **c)
        if status == 'opaque':
            require(not c and not q and st['eligible'] is None, 'opaque with tree data')
            row['reason'] = r['reason']
        else:
            require(status == 'imported' and c['rows'] > 0, 'unexpected tree')
            require((r['nodes'], r['rows'], r['faults']) ==
                    (c['native_nodes'], c['rows'], len(q)), 'tree counts')
            categories = importer.counters(q, r['gaps'])
            reasons = dict(Counter(reason for _, reason in q))
            require(categories == r['counters'] and reasons == r['fault_names'], 'reason counts')
            require(categories['eligible'] is st['eligible'] is r['eligible'], 'eligibility')
            row.update(counters=categories, fault_names=reasons, gaps=r['gaps'])
        rows.append(row)
    require(not stats and not counts and not faults, 'unassigned records')
    return rows


def totals(rows):
    c = Counter(files=len(rows), trees=0, opaque=0, eligible=0, quarantined=0)
    for row in rows:
        if row['status'] == 'opaque':
            c['opaque'] += 1
        else:
            c['trees'] += 1
            c['eligible' if row['eligible'] else 'quarantined'] += 1
            for k in ['native_nodes', 'rows', 'provisions']:
                c[k] += row[k]
    return c


def encoded(rows):
    return ''.join(bundle.canon(r)+'\n' for r in rows).encode()


def check(gen, commit, ownership_map, census=None):
    gen = gen.resolve()
    require(not any((p / 'SEALED.md').exists() for p in (gen, *gen.parents)), 'sealed path')
    index = (gen / 'shards.json').read_bytes()
    items = json.loads(index)
    names = [item['shard'] for item in items]
    require(names and all(re.fullmatch('s[0-9]+', n) for n in names)
            and sorted(names) == sorted(p.name for p in gen.glob('s[0-9]*') if p.is_dir()),
            'shard list')
    inventory = defaultdict(set)
    pins = dict(import_commit=commit, implementation=bundle.implementation_sha(),
                index_sha256=digest(index))
    owner = digest(ownership_map.read_bytes())
    rows = []
    for item in items:
        sh = bundle.Shard.load(gen / item['shard'])
        m = sh.manifest
        require(all(m[k] == v for k, v in item.items()), 'manifest mismatch')
        require(m['reload_digest_equal'] and m['reload_replay_ok'] == m['trees'], 'replay')
        require(m['ownership'] and m['ownership']['map_sha256'] == owner, 'ownership map')
        for k, v in dict(snapshot=m['pin'], import_commit=m['commit'],
                         implementation=m['implementation'], ownership=m['ownership'],
                         summary=m['input']['run_summary_sha256']).items():
            require(v == pins.setdefault(k, v), 'mixed input: '+k)
        validate(sh, inventory)
        part = ledger(sh)
        c = totals(part)
        require((c['files'], c['trees'], c['opaque'], c['rows'], c['quarantined']) ==
                (m['files'], m['trees'], m['opaque'], m['nodes'], m['quarantined_trees']),
                'manifest counts')
        rows.extend(part)
        del sh
    rows.sort(key=lambda r: r['file'])
    require(len({r['file'] for r in rows}) == len(rows), 'duplicate file')
    eligible = ''.join(r['file']+'\n' for r in rows if r['eligible'])
    require(not any('\n' in r['file'] for r in rows), 'ambiguous filename')
    pins.update(eligible_files_sha256=digest(eligible.encode()), ledger_sha256=digest(encoded(rows)))
    total = totals(rows)
    require(len({r['tree'] for r in rows if r['status'] == 'imported'}) == total['trees'],
            'duplicate tree')
    sources = inventory['file'] | inventory['held']
    total.update(source_blobs=len(sources), text_only_blobs=len(inventory['text'] - sources),
                 all_blobs=len(sources | inventory['text']))
    if census is not None:
        require(all(census['pins'].get(k) == v for k, v in pins.items() if k != 'ledger_sha256'),
                'census pin')
        require(total['files'] == census['files'] and total['trees'] == census['all']['documents']
                and all(total[k] == census['all'][k] for k in
                        ('native_nodes', 'rows', 'provisions', 'eligible')), 'census counts')
    return dict(build_pin=digest(encoded([pins])), pins=pins, totals=total,
                checker_sha256=digest(Path(__file__).read_bytes()),
                census_checked=census is not None), rows


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('gen', type=Path)
    ap.add_argument('out', type=Path)
    ap.add_argument('--commit', required=True)
    ap.add_argument('--ownership-map', required=True, type=Path)
    ap.add_argument('--census', required=True, type=Path)
    args = ap.parse_args()
    summary, records = check(args.gen, args.commit, args.ownership_map,
                             json.loads(args.census.read_bytes()))
    args.out.mkdir(exist_ok=False)
    bundle._atomic(str(args.out / 'eligibility.jsonl'), encoded(records))
    bundle._atomic(str(args.out / 'pin.json'), encoded([summary]))
