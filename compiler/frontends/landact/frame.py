"""Rebuild a direct per-file transfer frame, with no dependency on prior outputs.

prepare SCOPE HELD TAX SELECTION FRAME reads metadata only. Retain manifest
SHA out of band. extract FRAME SHARD DEST SHA creates a single input for
`owned stage DEST` on the holding server. Never walk a parent directory.
Use the explicit rows, not directory expansion, for emission. Reconcile both
runs' stats independently per shard. The manifest describes inputs, not
measurements: no number of successful extractions proves a tree was built.
"""
import argparse
from collections import Counter
import gzip
import hashlib
import itertools
import json
from pathlib import Path
import tempfile

from . import census, children, owned, run


def _read_ids(path):
    return path.read_text(encoding='utf-8').split('\n')[:-1]


def _verify(scope, held, tax, selection, tmp):
    # Re-derive the claim filter, P7 exclusion, gap ledger and deterministic
    # sample independently of this partition, including every renamed file.
    claims = selection / 'claims.tsv'
    original = json.loads((selection / 'select.json').read_bytes())
    rebuilt = owned.draw(scope, held, claims, tax, tmp)
    for section in ('eligible', 'excluded', 'sample'):
        if rebuilt[section] != original[section]:
            raise ValueError('changed selection: ' + section)
    for name in ('eligible.txt', 'sample.txt', 'sample.tsv', 'gaps.txt', 'gap_only_units.txt'):
        if owned.digest(selection / name) != owned.digest(tmp / name):
            raise ValueError('changed ' + name)
    return original


def _rows(index, owners, ids, gaps, held, meta, size):
    """Original direct order, then children by original shard and id."""
    last = -1
    left = ids.copy()
    parents = {}
    outside = gaps.copy()
    with gzip.open(index, 'rt', encoding='utf-8') as source:
        for n, lines in itertools.groupby(source, lambda line: int(line.split('\t', 1)[0])):
            if n <= last:
                raise ValueError('shard order')
            rows = []
            for line in lines:
                _, unit, act, path, stated, url = line.rstrip('\n').split('\t')
                key = unit + '/' + act
                if key in gaps:
                    if key not in outside:
                        raise ValueError('duplicate gap')
                    outside.remove(key)
                elif unit not in owners:
                    continue
                elif key in ids:
                    if key not in left:
                        raise ValueError('duplicate direct id')
                    left.remove(key)
                    rows.append((key, unit, act, path, stated, url, *held[key]))
                elif not path.endswith('.md') and key not in parents:
                    parents[key] = (n, path, url)
                else:
                    raise ValueError('unexpected direct id')
                last = n
            if rows:
                yield n, 'direct', rows
    if outside or last < 0:
        raise ValueError('unmatched gaps or no shards')
    expanded = []
    for key in sorted(left):
        parent, _, name = key.rpartition('/')
        if parent not in parents:
            raise ValueError('unmatched child')
        sn, path, url = parents[parent]
        cp = path + '/' + name + '.md'
        unit, _, act = key.partition('/')
        if Path(meta[unit]['root']) / cp != Path(held[key][1]):
            raise ValueError('mismatched child path')
        expanded.append((sn, (key, unit, act, cp, '', url, *held[key])))
    expanded.sort(key=lambda item: item[0])
    for sn, start in enumerate(range(0, len(expanded), size), last + 1):
        yield sn, 'children', [r for _, r in expanded[start:start+size]]
    yield last, 'end', len(parents)


def _metadata(tmp, rows, meta, n, kind, selected, sample, counters):
    groups = Counter()
    for row in rows:
        key, unit, _, cp, _, _, _, fp = row
        p, root = Path(cp), Path(meta[unit]['root'])
        if (not p.parts or p.is_absolute() or str(p) != cp or '..' in p.parts
                or 'coe-ecthr' in cp.lower() or 'sealed.md' in cp.lower().split('/')
                or not root.is_absolute() or root == Path(fp) or not Path(fp).is_relative_to(root)):
            raise ValueError('unsafe path')
        if key in selected:
            sample[kind] += 1
            if selected.pop(key) != '\t'.join(row):
                raise ValueError('inconsistent sample metadata')
        groups[census.country(unit)] += 1
    counters[kind].update(groups)
    data = ''.join('\t'.join(r)+'\n' for r in rows).encode()
    dest = tmp / f's{n}.tsv.gz'
    with dest.open('wb') as raw, gzip.GzipFile(filename='', fileobj=raw, mode='wb',
                                               compresslevel=3, mtime=0) as stream:
        stream.write(data)
    return dict(kind=kind, n=len(rows), countries=dict(groups), sha256=owned.digest(dest),
                tsv_sha256=hashlib.sha256(data).hexdigest())


def prepare(scope, held, tax, selection, out, *, size=2000):
    if size < 1 or out.exists():
        raise ValueError('positive shard size and new destination required')
    with tempfile.TemporaryDirectory(dir=out.parent) as d:
        tmp = Path(d)
        doc = _verify(scope, held, tax, selection, tmp / 'check')
        ids = set(_read_ids(selection/'eligible.txt'))
        gaps = set(_read_ids(selection/'gaps.txt'))
        owners = owned._claims(selection/'claims.tsv')
        selected = {r.partition('\t')[0]: r for r in _read_ids(selection/'sample.tsv')}
        if (len(ids) != doc['eligible']['n'] or len(gaps) != doc['excluded']['gap']
                or gaps & ids or len(selected) != doc['sample']['n']):
            raise ValueError('inconsistent frame')
        pick = children._held(held, dict.fromkeys(ids), run.tax_profiles(tax))
        units = json.loads((scope/'UNITS.json').read_bytes())['units']
        meta = {u['unit']: u for u in units if 'excluded' not in u and u['unit'] in owners}
        if meta.keys() != owners:
            raise ValueError('missing unit')
        dest = tmp/'result'
        dest.mkdir()
        (dest/'UNITS.json').write_text(json.dumps(dict(units=list(meta.values())), sort_keys=True),
                                       encoding='utf-8')
        counters = dict(direct=Counter(), children=Counter(),
                        gap=Counter(census.country(i.partition('/')[0]) for i in gaps))
        shards, sample = {}, dict(direct=0, children=0)
        for n, kind, rows in _rows(scope/'FILES.tsv.gz', owners, ids, gaps, pick, meta, size):
            if kind == 'end':
                last, parents = n, rows
                break
            shards[str(n)] = _metadata(dest, rows, meta, n, kind, selected, sample, counters)
        direct, count = counters['direct'].total(), counters['children'].total()
        if selected or direct + count != len(ids):
            raise ValueError('incomplete coverage')
        groups = set().union(*counters.values())
        countries = {g: {k: c[g] for k, c in counters.items()} for g in groups}
        result = dict(eligible=doc['eligible'], direct=direct, children=count, sample=sample,
                      countries=countries, shards=shards, parents=parents,
                      empty=[n for n in range(last+1) if str(n) not in shards],
                      gaps_sha256=owned.digest(selection/'gaps.txt'),
                      sample_sha256=owned.digest(selection/'sample.tsv'),
                      units_sha256=owned.digest(dest/'UNITS.json'))
        (dest/'manifest.json').write_text(json.dumps(result, sort_keys=True, indent=1), encoding='utf-8')
        dest.rename(out)
    return result


def extract(root, shard, out, sha256):
    manifest = root/'manifest.json'
    if out.exists() or owned.digest(manifest) != sha256:
        raise ValueError('existing destination or changed frame')
    doc = json.loads(manifest.read_bytes())
    entry = doc['shards'].get(str(shard))
    path = root/f's{shard}.tsv.gz'
    if (not entry or owned.digest(path) != entry['sha256']
            or owned.digest(root/'UNITS.json') != doc['units_sha256']):
        raise ValueError('missing or changed shard')
    data = gzip.decompress(path.read_bytes())
    rows = [line.split('\t') for line in data.decode().split('\n')[:-1]]
    if hashlib.sha256(data).hexdigest() != entry['tsv_sha256'] or len(rows) != entry['n']:
        raise ValueError('shard content mismatch')
    meta = {u['unit']: u for u in json.loads((root/'UNITS.json').read_bytes())['units']}
    with tempfile.TemporaryDirectory(dir=out.parent) as d:
        tmp = Path(d)
        children._write(tmp, rows, meta)
        (tmp/'sample.tsv').write_bytes(data)
        tmp.rename(out)
    return rows


def reconcile(ids, stats):
    """Reconcile the actual run.emit_files stats against an extracted shard.

    Parsing, byte or validator errors must remain visible at country level.
    The caller must separately verify held SHA and the detector's actual input
    tree set. Missing observations are not equivalent to explicit rejections.
    """
    expected = list(ids)
    left = set(expected)
    if not left or len(left) != len(expected):
        raise ValueError('empty or duplicate transfer')
    groups, rejects, trees = {}, {}, set()
    for row in stats:
        key = row['id']
        if key not in left or row['unit'] != key.partition('/')[0]:
            raise ValueError('unexpected result')
        left.remove(key)
        tree = row.get("tree_id")
        if tree:
            if tree in trees:
                raise ValueError("duplicate tree")
            trees.add(tree)
        c = groups.setdefault(census.country(row['unit']), dict(ok=0, reject=0))
        if row['route'] != 'emit' or row.get('errors'):
            errors = '; '.join(row.get('errors') or [])
            rejects[key] = row['route'] + (': '+errors if errors else '')
        elif not tree:
            rejects[key] = 'tree'
        elif row.get('sha_ok') is not True:
            rejects[key] = 'bytes'
        elif row.get('replay') != 'pass':
            rejects[key] = 'replay'
        elif row.get('validator') != 'pass':
            rejects[key] = 'validator'
        c['reject' if key in rejects else 'ok'] += 1
    if left:
        raise ValueError('missing result')
    return dict(countries=groups, rejects=rejects)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True)
    build = commands.add_parser('prepare')
    build.set_defaults(fn=prepare)
    for arg in ('scope', 'held', 'tax', 'selection', 'out'):
        build.add_argument(arg, type=Path)
    part = commands.add_parser('extract')
    part.set_defaults(fn=extract)
    part.add_argument('root', type=Path)
    part.add_argument('shard', type=int)
    part.add_argument('out', type=Path)
    part.add_argument('sha256')
    args = vars(parser.parse_args())
    args.pop('fn')(**args)
