"""B1 draw after ownership assignment. Read the frozen existence pass, not a staged
subset or a second discovery of source files. Recover index rows for the draw,
then stage exactly the corresponding paths. b1.build checks each file digest.

    python -m compiler.frontends.landact.owned draw SCOPE HELD CLAIMS TAX OUT
    python -m compiler.frontends.landact.owned stage OUT | ...
    python -m compiler.frontends.landact.b1 build --out OUT

SCOPE is the full prepared runner input (including unit metadata). CLAIMS has
one row per claimed unit with eligible inputs; record all gap-only units too.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
from pathlib import Path
import random
import stat
import sys
import tarfile
import time

from . import b1


LINT = Path('/data/lint')


def _alias(root, link, path):
    """Two exact inventory layouts, not a general permission to follow links."""
    units = LINT / 'nat2/corpora'
    dest = LINT / 'corpora'
    rel = link.relative_to(root)
    if root == units / 'br-originais' and len(rel.parts) == 1 and link != path:
        return dest / 'brazil-law/federal/textos-originais' / rel
    if root == units / 'pt-serie2' and path == link and rel.suffix == '.md':
        return dest / 'portugal-law/serie-2' / rel.with_suffix('') / 'texto.md'
    raise ValueError('redirected')


def guard(root, path, *, direct=False):
    """Check each ancestor before entering it, including any alias target.
    Return a direct path. No link chains, relative redirects or marker links.
    """
    root, path = Path(root), Path(path)
    if not root.is_absolute() or not path.is_relative_to(root) or '..' in path.parts:
        raise ValueError('outside unit')
    if 'coe-ecthr' in str(path).lower() or 'sealed.md' in str(path).lower().split('/'):
        raise ValueError('sealed')
    for d in [*reversed(path.parents), path]:
        try:
            mode = d.lstat().st_mode
        except FileNotFoundError:
            if d == path:
                return path  # caller requires a regular file before reading
            raise
        if stat.S_ISLNK(mode):
            if direct or not d.is_relative_to(root):
                raise ValueError('redirected')
            target = _alias(root, d, path)
            if d.readlink() != target:
                raise ValueError('redirected')
            return guard(LINT / 'corpora', target / path.relative_to(d), direct=True)
        if d != path:
            try:
                (d / 'SEALED.md').lstat()
            except FileNotFoundError:
                continue
            raise ValueError('sealed')
    return path


def digest(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def _claims(p):
    owned = set()
    with p.open(encoding='utf-8') as f:
        for line in f:
            unit, job, _ = line.rstrip('\n').split('\t')
            if not unit or unit in owned or job != 'glc-f-land-act':
                raise ValueError('invalid claim')
            owned.add(unit)
    if not owned:
        raise ValueError('empty claims')
    return owned


def _rows(index, pick, meta):
    """Resolve exact ids and one-level directory expansions without consulting a
    partial mirror. A collision, missing id or mismatched directory is fatal."""
    rows = {}
    children = {}
    for i in pick:
        parent, _, name = i.rpartition('/')
        children.setdefault(parent, []).append(name)
    with gzip.open(index, 'rt', encoding='utf-8') as f:
        for line in f:
            _, unit, act, cp, stated, url = line.rstrip('\n').split('\t')
            key = unit + '/' + act
            found = [(key, act, cp, stated)] if key in pick else []
            if not cp.endswith('.md'):
                for name in children.get(key, ()):
                    found.append((key + '/' + name, act + '/' + name, cp + '/' + name + '.md', ''))
            for i, a, path, n in found:
                h, fp = pick[i]
                root = Path(meta[unit]['root'])
                if (i in rows or not Path(fp).is_relative_to(root) or
                        (i != key and root / path != Path(fp))):
                    raise ValueError('ambiguous held path: ' + i)
                rows[i] = (i, unit, a, path, n, url, h, fp)
    if rows.keys() != pick.keys():
        raise ValueError('drawn id missing from index')
    return [rows[i] for i in sorted(rows)]


def draw(scope, held, claims, tax_file, out):
    from . import run as R
    owners = _claims(claims)
    tax = R.tax_profiles(tax_file)
    index = scope / 'FILES.tsv.gz'
    doc = json.loads((scope / 'UNITS.json').read_bytes())
    meta = {u['unit']: u for u in doc['units'] if 'excluded' not in u}
    files_sha = digest(index)
    if doc.get('files_sha256', files_sha) != files_sha:
        raise ValueError('scope hash changed')
    held_rows = b1.held_routes(held)
    ids, missing, profiles = [], [], []
    for i, (route, h, path) in held_rows.items():
        u = i.partition('/')[0]
        if u not in meta or 'coe-ecthr' in path.lower():
            raise ValueError('unexpected unit')
        if route == 'gap':
            missing.append(i)
        elif route != 'parse' or len(h) != 64:
            raise ValueError('unexpected inventory route or digest')
        elif h in tax:
            profiles.append(i)
        else:
            ids.append(i)
    ids.sort()
    active = {i.partition('/')[0] for i in ids}
    if not owners <= active:
        raise ValueError('claim without eligible inventory')
    other = active - owners
    eligible = [i for i in ids if i.partition('/')[0] in owners]
    gaps = sorted(i for i in missing if i.partition('/')[0] not in other)
    gap_only = {i.partition('/')[0] for i in gaps} - owners
    drawn = sorted(random.Random(b1.SEED).sample(eligible, min(len(eligible), b1.N)))
    picked = {i: held_rows[i][1:] for i in drawn}
    del held_rows
    rows = _rows(index, picked, meta)
    units = sorted({r[1] for r in rows})
    sel = dict(eligible=dict(n=len(eligible), sha256=b1.list_hash(eligible), scope=b1.SCOPE,
                             files_tsv_sha256=files_sha, inventory_sha256=digest(held),
                             preclaim_sha256=b1.list_hash(ids), preclaim_n=len(ids),
                             claims_sha256=digest(claims), units_sha256=digest(scope / 'UNITS.json'),
                             tax_sha256=digest(tax_file), owned_units=len(owners),
                             rule='Frozen held non-profile ids, expanded before filtering by claimed unit'),
               excluded=dict(other_units=len(other), other_ids=len(ids)-len(eligible), gap=len(gaps),
                             gap_only=len(gap_only), other_gaps=len(missing)-len(gaps),
                             gap_list='gaps.txt', tax_profile=len(profiles),
                             rule='Omit assigned-away units. Keep missing-only units on the gap ledger.'),
               sample=dict(n=len(drawn), sha256=b1.list_hash(drawn), seed=b1.SEED,
                           rule='random.Random(seed).sample(sorted eligible ids, min(n, 2000))'),
               units=len(units), selected=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
    out.mkdir()
    for name, entries in [('eligible', eligible), ('sample', drawn), ('gaps', gaps),
                          ('other_units', sorted(other)), ('gap_only_units', sorted(gap_only))]:
        b1._w(str(out / (name + '.txt')), ''.join(i + '\n' for i in entries))
    b1._w(str(out / 'claims.tsv'), claims.read_text(encoding='utf-8'))
    b1._w(str(out / 'sample.tsv'), ''.join('\t'.join(p) + '\n' for p in rows))
    b1._w(str(out / 'stage.list'), ''.join(p[7].lstrip('/') + '\n' for p in rows))
    subset = dict(family=doc.get('family'), b1_of=b1.SCOPE, scope_files_sha256=files_sha,
                  units=[meta[u] for u in units])
    for name, data in [('UNITS.json', subset), ('select.json', sel)]:
        b1._w(str(out / name), json.dumps(data, indent=1, ensure_ascii=False, sort_keys=True))
    return sel


def stage(out):
    """Called where the corpus is held; keep original timestamps for source provenance."""
    roots = {u['unit']: u['root'] for u in json.loads((out / 'UNITS.json').read_bytes())['units']}
    with tarfile.open(fileobj=sys.stdout.buffer, mode='w|', dereference=True) as tar:
        for line in (out / 'sample.tsv').read_text(encoding='utf-8').split('\n'):
            if not line:
                continue
            _, unit, _, _, _, _, expected, path = line.split('\t')
            p = guard(roots[unit], path)
            if not p.is_file() or digest(p) != expected:
                raise ValueError('source changed')
            tar.add(p, arcname=path.lstrip('/'), recursive=False)


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest='command', required=True)
    sel = sub.add_parser('draw')
    for arg in ('scope', 'held', 'claims', 'tax_file', 'out'):
        sel.add_argument(arg, type=Path)
    sub.add_parser('stage').add_argument('out', type=Path)
    args = parser.parse_args()
    if args.command == 'draw':
        print(json.dumps(draw(args.scope, args.held, args.claims, args.tax_file, args.out)))
    else:
        stage(args.out)


if __name__ == '__main__':
    main()
