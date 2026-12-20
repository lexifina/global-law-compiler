"""Whole-generation candidate rates, by country and by publisher unit.

Run on a complete generation or in parallel on disjoint ranges of its shards:
    python -m compiler.frontends.repoact.census GEN REPORT COMMIT --range 0:711
    python -m compiler.frontends.repoact.census GEN REPORT COMMIT --combine 711

The interval check uses normalized UTF-8, not a reconstruction from labels.
The high-confidence screens are leads for review, *not* adjudicated errors.
A document is counted once; a serious candidate takes priority over closing.
The TSV files include low-confidence hits for review, not in headline rates.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import gzip
import hashlib
import io
import json
from pathlib import Path
import re

from compiler.tests.shared import absorb


def country(unit):
    match = re.fullmatch(r'[2lns]:([a-z]{2})(?:-.+)?', unit)
    if not match:
        raise ValueError(f'unknown publisher unit {unit}')
    return match[1].upper()


def count_doc(high, low, faults):
    high = set(high)
    serious = high - {'signature'}
    out = Counter(documents=1, lost=int(bool(faults)), serious_high=int(bool(serious)),
                  closing_only_high=int(bool(high) and not serious), any_high=int(bool(high)), any_low=int(bool(low)))
    out.update(high)
    return out


def physical(rows, sha, data):
    """Instrument and division hulls are not text owners in this profile."""
    defects = set()
    separators = '\u0009\u000a\u000b\u000c\u000d\u0020\u0085\u00a0\u1680\u2000\u2001\u2002\u2003' \
                 '\u2004\u2005\u2006\u2007\u2008\u2009\u200a\u2028\u2029\u202f\u205f\u3000'
    try:
        data.decode('utf-8')
    except UnicodeDecodeError:
        defects.add('encoding')
    pos = 0
    spans = sorted((a, b, s) for r in rows if r['kind'] not in ('instrument', 'division')
                   for s, a, b, *_ in r['segments'])
    for a, b, s in spans:
        if s != sha or not 0 <= a <= b <= len(data):
            defects.add('range')
            continue
        if (a < len(data) and data[a] & 192 == 128) or (b < len(data) and data[b] & 192 == 128):
            defects.add('encoding')
        if a < pos and b > a:
            defects.add('overlap')
        if a > pos and data[pos:a].decode('utf-8', 'surrogateescape').strip(separators):
            defects.add('gap')
        pos = max(pos, b)
    if data[pos:].decode('utf-8', 'surrogateescape').strip(separators):
        defects.add('gap')
    return sorted(defects)


def _hash(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def _pin():
    return {'detector_sha256': _hash(Path(absorb.__file__)), 'census_sha256': _hash(Path(__file__))}


def _write(path, obj):
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(obj, sort_keys=True, indent=1) + '\n')
    tmp.replace(path)


def scan(d, out, commit):
    manifest = d / 'manifest.json'
    m = json.loads(manifest.read_bytes())
    if m['exit'] or m['commit'] != commit:
        raise ValueError(f'build mismatch: {d}')
    units = defaultdict(Counter)
    blobs = absorb.Blobs(str(d))
    formats = absorb._formats(str(d))
    n, nodes, hits, seen, issues = 0, 0, 0, set(), {}
    out.mkdir(parents=True, exist_ok=True)
    path = out / (d.name + '.tsv.gz')
    tmp = path.with_suffix('.tmp')
    with (gzip.GzipFile(tmp, 'wb', compresslevel=3, mtime=0) as stream,
          io.TextIOWrapper(stream, encoding='utf-8') as f):
        print(*absorb.HIT_COLUMNS, sep='\t', file=f)
        for rows in absorb.iter_trees(str(d)):
            root = rows[0]
            tid = root['tree_id']
            unit = root['ext']['unit']
            if tid in seen or root['kind'] != 'instrument':
                raise ValueError(f'bad tree order: {d} {tid}')
            seen.add(tid)
            (sha, a, b, _), = root['segments']
            data = blobs(sha)
            if data is None or a != 0 or b != len(data) or hashlib.sha256(data).hexdigest() != sha:
                raise ValueError(f'text mismatch: {d} {tid}')
            faults = physical(rows, sha, data)
            if faults:
                issues[tid] = {'unit': unit, 'issues': faults}
            th = absorb.scan_tree(rows, lambda h: data if h == sha else blobs(h), 'repoact', d.name, formats)
            n += 1
            nodes += len(rows)
            hits += len(th)
            for h in th:
                print(*(str(x).replace('\t', ' ').replace('\n', ' ').replace('\r', ' ') for x in h), sep='\t', file=f)
            units[unit].update(count_doc([h.cls for h in th if h.conf == 'high'],
                                         [h.cls for h in th if h.conf != 'high'], faults))
    if n != m['verdicts']['routes'].get('emit', 0):
        raise ValueError(f'incomplete set: {d} {n}')
    tmp.replace(path)
    result = dict(**_pin(), commit=commit, shard=d.name, manifest_sha256=_hash(manifest), hits_sha256=_hash(path),
                  units=units, trees=n, nodes=nodes, hits=hits, issues=issues)
    _write(out / (d.name + '.json'), result)
    return result


def combine(out, shards, commit, gen=None):
    pin = _pin()
    parts, units, countries = {}, defaultdict(Counter), defaultdict(Counter)
    total = Counter()
    nodes = hits = 0
    for name in shards:
        path = out / (name + '.json')
        item = json.loads(path.read_bytes())
        if (name in parts or item['commit'] != commit or item['shard'] != name
                or any(item[k] != v for k, v in pin.items())
                or item['hits_sha256'] != _hash(out / (name + '.tsv.gz'))
                or gen and item['manifest_sha256'] != _hash(gen / name / 'manifest.json')):
            raise ValueError(f'mismatched evidence: {name}')
        counts = item['units']
        if (sum(v['documents'] for v in counts.values()) != item['trees']
                or sum(v['lost'] for v in counts.values()) != len(item['issues'])):
            raise ValueError(f'incomplete census: {name}')
        for unit, record in counts.items():
            units[unit].update(record)
            countries[country(unit)].update(record)
            total.update(record)
        parts[name] = _hash(path)
        nodes += item['nodes']
        hits += item['hits']
    if not parts:
        raise ValueError('empty census')
    return dict(**pin, commit=commit, shards=parts, countries=countries, units=units,
                total=total, hits=hits, nodes=nodes,
                note='High confidence leads by emitted document, not confirmed errors. '
                     'Closing excludes documents with serious leads. Lost = physical interval defects.')


def tables(out, result):
    _write(out / 'summary.json', result)
    keys = ['documents', 'lost', 'serious_high', 'closing_only_high', 'any_high', 'any_low']
    classes = sorted(set(result['total']) - set(keys))
    for level in ['countries', 'units']:
        path = out / (level + '.tsv')
        tmp = path.with_suffix('.tmp')
        with tmp.open('w') as f:
            print(level, *keys, 'serious_candidate_pct', 'closing_only_candidate_pct', *classes, sep='\t', file=f)
            for k, c in sorted(result[level].items()):
                print(k, *(c[i] for i in keys), *(f'{100*c[i]/c["documents"]:.6f}' for i in keys[2:4]),
                      *(c[i] for i in classes), sep='\t', file=f)
        tmp.replace(path)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('generation', type=Path)
    p.add_argument('report', type=Path)
    p.add_argument('commit')
    choices = p.add_mutually_exclusive_group(required=True)
    choices.add_argument('--range', help='start:end[:step], exclusive end')
    choices.add_argument('--combine', type=int, help='expected number of shards')
    args = p.parse_args()
    if args.range:
        for i in range(*map(int, args.range.split(':'))):
            item = scan(args.generation / f's{i:02d}', args.report, args.commit)
            print(item['shard'], item['trees'], item['nodes'], item['hits'], len(item['issues']), flush=True)
    else:
        result = combine(args.report, [f's{i:02d}' for i in range(args.combine)], args.commit, args.generation)
        tables(args.report, result)
        print(json.dumps(result['total'], sort_keys=True))


if __name__ == '__main__':
    main()
