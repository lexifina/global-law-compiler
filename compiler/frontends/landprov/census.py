"""Stream one frozen scope through the builder and shared detector, without storing trees.

The TSV row (not its number of interchangeable source files) is the denominator.
Keep gaps, profiles, unread members and held repeats visible beside the rates.
Results are screening leads for reading, not an acceptance decision.
"""
import argparse
import gzip
import io
import hashlib
import json
import os
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path

from compiler.tests.shared import absorb
from compiler.frontends.common import absorb_census as shared
from . import run


def screen(one, shard):
    nodes, blobs = one['node'], one['_blobs']
    texts = {}
    for sha, a, b, *_ in nodes[0]['segments']:
        buf = blobs[sha]
        if a or len(buf) != b or run.adapter.sha(buf) != sha:
            raise ValueError('unexpected root span')
        texts[sha] = buf
    if one.get('_held'):
        # Shared blobs can legitimately have identical extents on *different*
        # members. Children have inherited their member index in _bind_members.
        by_member = defaultdict(list)
        for n in nodes[1:]:
            by_member[n['ext']['member']].append(n)
        problems = set()
        for m in one['_member_map']:
            if m['read']:
                problems.update(shared.physical([nodes[0], *by_member[m['position']]],
                                                m['text_sha256'], texts[m['text_sha256']]))
        faults = sorted(problems)
    else:
        faults = shared.physical(nodes, texts)
    hits = absorb.scan_tree(nodes, blobs.get, 'landprov', shard,
                            {t['text_sha256']: t.get('method') or t['extractor'] for t in one['text']})
    return shared.count_doc([x.cls for x in hits if x.conf == 'high'],
                            [x.cls for x in hits if x.conf != 'high'], faults), faults, hits


def rows(scope):
    with gzip.open(scope / 'FILES.tsv.gz', 'rt') as stream:
        for line in stream:
            p = line.rstrip('\n').split('\t')
            yield p[0], dict(unit=p[1], act_id=p[2], corpus_path=p[3], stated=int(p[4]) if p[4] else None,
                             official_url=p[5] or None, files=int(p[6]), title=p[7] or None,
                             stated_pre=int(p[8]) if len(p) > 8 and p[8] else 0)


@lru_cache(maxsize=1)
def inputs(scope):
    return run.units_meta(scope), run.tax_profiles()


def build(job):
    scope, shard, row = job
    meta, tax = inputs(scope)
    uid = row['unit'] + '/' + row['act_id']
    e = meta[row['unit']]
    fp = Path(run.staged(os.path.join(e['root'], row['corpus_path'])))
    if 'coe-ecthr' in fp.parts or '..' in fp.parts or (fp / 'SEALED.md').exists():
        raise ValueError('restricted path')
    if fp.is_file():
        files = {fp.name: fp.read_bytes()}
        row['single_file'] = True
    else:
        files = run.read_folder(fp) if fp.is_dir() else {}
    c = Counter(rows=1, files=len(files), file_count_changed=int(len(files) != row['files']))
    faults, hits = [], []
    if not files:
        route = 'gap'
    elif any(run.adapter.sha(b) in tax for b in files.values()):
        route = 'profile'
    else:
        one = run.adapter.build_act(run.unit_rec(e), row, files, run.keys, 'landprov-census')
        c['notread'] = len(one.get('notread', ()))
        route = 'empty'
        if one.get('tree'):
            route = 'held' if one.get('_held') else 'emit'
            totals, faults, hits = screen(one, 's%02d' % int(shard))
            c.update(totals)
            c.update({k: one['_stats'].get(k, 0) for k in ('nodes', 'provisions', 'unparsed')})
    c[route] += 1
    return row['unit'], uid, c, faults, hits


def execute(scope, out, workers, commit, countries=()):
    out.mkdir(parents=True, exist_ok=False)
    jobs = ((scope, shard, row) for shard, row in rows(scope)
            if not countries or shared.country(row['unit']) in countries)
    by = defaultdict(Counter)
    cc = defaultdict(Counter)
    with (gzip.GzipFile(out / 'screen.jsonl.gz.part', 'wb', compresslevel=2, mtime=0) as gz,
          io.TextIOWrapper(gz, encoding='utf-8') as f, ProcessPoolExecutor(workers) as pool):
        for i, (unit, uid, c, faults, hits) in enumerate(pool.map(build, jobs, chunksize=15), 1):
            by[unit].update(c)
            cc[shared.country(unit)].update(c)
            print(json.dumps([uid, c, faults, hits], ensure_ascii=False, separators=(',', ':')), file=f)
            if i % 1000 == 0:
                print(i, unit, flush=True)
    (out / 'screen.jsonl.gz.part').rename(out / 'screen.jsonl.gz')
    summary = dict(commit=commit, hits=absorb.HIT_COLUMNS, detector_sha256=hashlib.sha256(
        Path(absorb.__file__).read_bytes()).hexdigest(), units=dict(by), countries=dict(cc),
        scope_sha256=hashlib.sha256((scope / 'FILES.tsv.gz').read_bytes()).hexdigest())
    for name, c in sorted(cc.items()):
        print(name, *(c[k] for k in ('rows', 'documents', 'lost', 'serious_high', 'closing_only_high', 'any_low')))
    (out / 'summary.part').write_text(json.dumps(summary, sort_keys=True, indent=1))
    (out / 'summary.part').replace(out / 'summary.json')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('scope', type=Path)
    p.add_argument('out', type=Path)
    p.add_argument('commit')
    p.add_argument('--workers', type=int, default=1)
    p.add_argument('--countries', nargs='*')
    execute(**vars(p.parse_args()))
