"""Read-only whole-store screen. Includes quarantined trees; not a verdict.

Run on the full output of taxast.bundle, not a drawn sample. Do not include
any quoted source text in the proposed-boundary or candidate ledgers.
"""
import argparse
from collections import Counter, defaultdict
from functools import lru_cache
import gzip
from hashlib import sha256
import json
from pathlib import Path

from compiler.frontends.common import absorb_census, boundaries
from compiler.tests.glcv.bundle import Bundle
from compiler.tests.glcv import checks
from compiler.tests.shared import absorb
from . import boundary_review


def coverage(ix, rows, blob):
    """Exact partition with the profile's own-word pieces, including root residue."""
    regions = ix.extent(rows[0])
    if not regions:
        if any(row['segments'] for row in rows):
            raise ValueError('unbound child')
        return Counter(no_rendition=1)
    (sha, a, b), = regions
    data = blob(sha)
    if data is None or sha256(data).hexdigest() != sha or a != 0 or b != len(data):
        raise ValueError('root blob mismatch')
    parts = sorted(part for row in rows for part in ix.own_pieces(row))
    gaps = overlap = pos = 0
    for h, start, end in parts:
        if h != sha or not 0 <= start < end <= b:
            raise ValueError('piece outside root')
        if data[start] & 192 == 128 or (end < b and data[end] & 192 == 128):
            raise ValueError('piece inside character')
        gaps += max(0, start - pos)
        overlap += max(0, pos - start)
        pos = max(end, pos)
    gaps += b - pos
    return Counter(bytes=b, parts=len(parts), lost=int(bool(gaps or overlap)),
                   gap_bytes=gaps, overlap_bytes=overlap, aligned=1)


def measure(rows, blob, shard, formats):
    ix = checks.Index(Bundle(tables={'node': rows}))
    if ix.dup_keys:
        raise ValueError('duplicate node key')
    physical = coverage(ix, rows, blob)
    hits = absorb.scan_tree(rows, blob, 'glc-p7-tax', shard, formats)
    proposals = list(boundary_review.candidates(rows, blob, ix))
    c = absorb_census.count_doc({h.cls for h in hits if h.conf == 'high'},
                                {h.cls for h in hits if h.conf != 'high'}, False)
    c.update(physical)
    c.update(rows=len(rows), hits=len(hits), candidate_docs=int(bool(hits)),
             proposals=len(proposals), proposal_docs=int(bool(proposals)))
    c.update('hit:' + h.conf + ':' + h.cls for h in hits)
    for prop in proposals:
        c.update('proposal:' + k for _, _, k in prop['proposed'][1:])
    for r in rows:
        tax = r['ext']['tax']
        c['provisions'] += r['kind'] == 'provision'
        c['native_nodes'] += 'seq' in tax
        c['headings'] += r['kind'] == 'heading'
        c['title_unproved'] += tax.get('title_gap') == 'title_unproved'
        c['location_only'] += 'title_match' in tax
        c['fallback'] += 'title_basis' in tax
        c.update('review:' + flag for flag in tax.get('native_review', ()))
    return c, hits, proposals


def rates(c):
    n = c['documents']
    # A candidate is not a confirmed fault. No credit for unbound trees.
    return dict(c, candidate_rate=c['candidate_docs'] / n,
                high_serious_candidate_rate=c['serious_high'] / n,
                high_closing_only_candidate_rate=c['closing_only_high'] / n,
                lost_rate=c['lost'] / c['aligned'] if c['aligned'] else None,
                serious=None, closing_only=None, unadjudicated=c['hits'])


def digest(p):
    return sha256(Path(p).read_bytes()).hexdigest()


def scan(gen, out, commit):
    if any((p / 'SEALED.md').exists() for p in (gen, *gen.parents)):
        raise ValueError('sealed path')
    shards = json.loads((gen / 'shards.json').read_text())
    if not shards or {p.name for p in gen.glob('s[0-9]*') if p.is_dir()} != {x['shard'] for x in shards}:
        raise ValueError('incomplete store')
    out.mkdir(exist_ok=False)
    total, countries, parsers = Counter(), defaultdict(Counter), defaultdict(Counter)
    pins = dict(import_commit=commit, index_sha256=digest(gen / 'shards.json'),
                code={m.__name__: digest(m.__file__) for m in
                      [checks, absorb, absorb_census, boundaries, boundary_review]},
                census_sha256=digest(__file__))
    files, eligible, seen = {}, [], set()
    tmp = out / 'review.jsonl.gz.tmp'
    with gzip.open(tmp, 'wt', encoding='utf-8', compresslevel=3) as log:
        for item in shards:
            name = item['shard']
            if Path(name).name != name:
                raise ValueError('invalid shard name')
            path = gen / name
            manifest = json.loads((path / 'manifest.json').read_text())
            if (manifest['commit'] != commit or manifest['digest'] != item['digest']
                    or not manifest['reload_digest_equal'] or manifest['reload_replay_ok'] != item['trees']):
                raise ValueError('pin or replay mismatch')
            for k, v in dict(snapshot=manifest['pin'], implementation=manifest['implementation'],
                             ownership=manifest['ownership'], summary=manifest['input']['run_summary_sha256']).items():
                if pins.setdefault(k, v) != v:
                    raise ValueError('mixed inputs')
            stats = [json.loads(x) for x in (path / 'stats.jsonl').read_text().splitlines()]
            expected = {r['id']: r for r in stats if r['status'] == 'imported'}
            if len(expected) != item['trees'] or len(stats) != item['files']:
                raise ValueError('file count mismatch')
            load, fmt = absorb.Blobs(str(path)), absorb._formats(str(path))
            for rows in absorb.iter_trees(str(path)):
                root = rows[0]['ext']['tax']
                f, doc = root['file'], root['doc']
                cc, parser = doc['cc'], doc['source'].get('parser') or 'unknown'
                tid = rows[0]['tree_id']
                if f in files or tid in seen:
                    raise ValueError('duplicate tree')
                seen.add(tid)
                st = expected.pop(f)
                c, hits, props = measure(rows, lru_cache(4)(load), name, fmt)
                if (c['native_nodes'], c['provisions'], len(rows), tid) != (
                        st['nodes'], st['provisions'], st['rows'], st['tree_id']):
                    raise ValueError('counts disagree')
                c['eligible'] = int(st['eligible'])
                if st['eligible']:
                    eligible.append(f)
                for group in (total, countries[cc], parsers[parser]):
                    group.update(c)
                files[f] = name
                print(json.dumps(dict(file=f, cc=cc, parser=parser, tree=tid, metrics=c,
                                      hits=[[h.node_key, h.cls, h.conf, h.blob, h.offset] for h in hits],
                                      proposals=props)), file=log)
            if expected:
                raise ValueError('missing trees')
            print(name, total['documents'], total['hits'], flush=True)
    tmp.replace(out / 'review.jsonl.gz')
    pins['eligible_files_sha256'] = sha256(''.join(f+'\n' for f in sorted(eligible)).encode()).hexdigest()
    report = dict(pins=pins, all=rates(total), files=sum(x['files'] for x in shards),
                  countries={k: rates(v) for k, v in countries.items()},
                  parsers={k: rates(v) for k, v in parsers.items()},
                  review_sha256=digest(out / 'review.jsonl.gz'))
    tmp = out / 'census.tmp'
    tmp.write_text(json.dumps(report, indent=2, sort_keys=True)+'\n')
    tmp.replace(out / 'census.json')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('gen', type=Path)
    ap.add_argument('out', type=Path)
    ap.add_argument('--commit', required=True)
    args = ap.parse_args()
    scan(args.gen.resolve(), args.out.resolve(), args.commit)
