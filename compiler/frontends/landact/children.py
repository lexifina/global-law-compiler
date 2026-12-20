"""Prepare a metadata-only supplement for a flat, claims-filtered transfer.

Before using it reconcile the flat run's actual stats: no supplemental id
may have been emitted. Use a separate clean mirror. For each sN run
`owned stage DIR/stage/sN` on the source host (seal, alias and byte checks), then
use the original pinned run reader on DIR shard N. Do not stage recursively.
"""
import argparse
from collections import Counter
import gzip
import itertools
import json
from pathlib import Path
import re
import tempfile

from . import owned, run


def _subtract(index, flat, owners, held, ids):
    # Reproduce the scope filter including inactive gap-only units. Require
    # exact rows, order, original shards, URLs and paths; don't trust id alone.
    gaps, active = set(), set()
    with gzip.open(held, 'rt', encoding='utf-8') as src:
        for line in src:
            key, route, _, _ = line.rstrip('\n').split('\t')
            (gaps if route == 'gap' else active).add(key.partition('/')[0])
    keep = owners | (gaps - active)
    parents, missing = {}, ids.copy()
    last = -1
    with (gzip.open(index, 'rt', encoding='utf-8') as src,
          gzip.open(flat, 'rt', encoding='utf-8') as passed):
        expected = (l for l in src if l.split('\t', 2)[1] in keep)
        for line, check in itertools.zip_longest(expected, passed):
            if line != check:
                raise ValueError('filtered scope mismatch')
            shard, unit, act, cp, _, _ = line.rstrip('\n').split('\t')
            if int(shard) < last:
                raise ValueError('shard order')
            last = int(shard)
            key = unit + '/' + act
            if key in ids:
                if key not in missing:
                    raise ValueError('duplicate direct row')
                missing.remove(key)
            elif not cp.endswith('.md') and unit in owners:
                if key in parents:
                    raise ValueError('duplicate directory')
                parents[key] = last
    if any(i.rpartition('/')[0] not in parents for i in missing):
        raise ValueError('not a child of a transferred directory')
    return {i: parents[i.rpartition('/')[0]] for i in missing}, last


def _held(held, missing, profiles):
    pick = {}
    with gzip.open(held, 'rt', encoding='utf-8') as f:
        for line in f:
            i, route, h, fp = line.rstrip('\n').split('\t')
            if i not in missing:
                continue
            path = Path(fp)
            if (i in pick or route != 'parse' or h in profiles or not re.fullmatch('[a-f0-9]{64}', h)
                    or not path.is_absolute() or str(path) != fp or '..' in path.parts
                    or 'coe-ecthr' in fp.lower() or 'sealed.md' in fp.lower().split('/')):
                raise ValueError('unsafe or inconsistent held child')
            pick[i] = (h, fp)
    if pick.keys() != missing.keys():
        raise ValueError('child not held')
    return pick


def _write(out, rows, meta):
    out.mkdir(exist_ok=True)
    units = [meta[u] for u in sorted({r[1] for r in rows})]
    (out / 'UNITS.json').write_text(json.dumps(dict(units=units), sort_keys=True), encoding='utf-8')


def prepare(scope, held, tax, selection, flat, out, *, size=2000):
    if size <= 0 or out.exists():
        raise ValueError('expected a positive shard size and a new destination')
    doc = json.loads((selection / 'select.json').read_bytes())
    claims, listing = selection / 'claims.tsv', selection / 'eligible.txt'
    units, index = scope / 'UNITS.json', scope / 'FILES.tsv.gz'
    for file, key in [(claims, 'claims_sha256'), (listing, 'sha256'), (tax, 'tax_sha256'),
                      (held, 'inventory_sha256'), (units, 'units_sha256'), (index, 'files_tsv_sha256')]:
        if owned.digest(file) != doc['eligible'][key]:
            raise ValueError('changed ' + key)
    owners = owned._claims(claims)
    ids = set(listing.read_text(encoding='utf-8').split('\n')[:-1])
    if len(ids) != doc['eligible']['n'] or {i.partition('/')[0] for i in ids} != owners:
        raise ValueError('inconsistent eligible frame')
    missing, last = _subtract(index, flat, owners, held, ids)
    pick = _held(held, missing, run.tax_profiles(tax))
    meta = {u['unit']: u for u in json.loads(units.read_bytes())['units'] if 'excluded' not in u}
    rows = owned._rows(index, pick, meta)
    rows.sort(key=lambda r: missing[r[0]])  # stable id order within each original shard
    if any(Path(r[3]).is_absolute() or '..' in Path(r[3]).parts or r[4] for r in rows):
        raise ValueError('unsafe child path or inherited count')
    sample = selection / 'sample.txt'
    want = set(sample.read_text(encoding='utf-8').split('\n')[:-1])
    overlap = sorted('\t'.join(r) for r in rows if r[0] in want)
    original = (selection / 'sample.tsv').read_text(encoding='utf-8').split('\n')
    if (owned.digest(sample) != doc['sample']['sha256'] or len(want) != doc['sample']['n']
            or overlap != sorted(r for r in original if r.partition('\t')[0] in missing)):
        raise ValueError('sample metadata disagreement')
    with tempfile.TemporaryDirectory(dir=out.parent) as d:
        tmp = Path(d)
        _write(tmp, rows, meta)
        files = tmp / 'FILES.tsv.gz'
        shards = {}
        (tmp / 'stage').mkdir()
        with files.open('wb') as fp, gzip.GzipFile(filename='', fileobj=fp, mode='wb', mtime=0) as dst:
            for n, start in enumerate(range(0, len(rows), size), last + 1):
                part = rows[start:start+size]
                dest = tmp / 'stage' / f's{n}'
                _write(dest, part, meta)
                tsv = dest / 'sample.tsv'
                tsv.write_text(''.join('\t'.join(r) + '\n' for r in part), encoding='utf-8')
                shards[str(n)] = dict(n=len(part), sha256=owned.digest(tsv),
                                      units_sha256=owned.digest(dest / 'UNITS.json'))
                for r in part:
                    dst.write(('\t'.join((str(n), *r[1:6])) + '\n').encode())
        result = dict(children=len(rows), direct=len(ids)-len(rows), sample=len(overlap),
                      parents=len({i.rpartition('/')[0] for i in missing}),
                      source_shards=dict(Counter(map(str, missing.values()))), shards=shards,
                      files_sha256=owned.digest(files), units_sha256=owned.digest(tmp / 'UNITS.json'),
                      flat_sha256=owned.digest(flat), eligible=doc['eligible'])
        (tmp / 'manifest.json').write_text(json.dumps(result, sort_keys=True, indent=1), encoding='utf-8')
        tmp.rename(out)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ('scope', 'held', 'tax', 'selection', 'flat', 'out'):
        parser.add_argument(arg, type=Path)
    parser.add_argument('--size', type=int, default=2000)
    prepare(**vars(parser.parse_args()))
