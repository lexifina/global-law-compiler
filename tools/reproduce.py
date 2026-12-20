"""Replay the EE/PL pilot runners on extracted source files; check EE/JP/PL bundles.

Run from the isolated workspace in docs/reproduce/trees.md, not the compiler checkout.
"""
import argparse
import hashlib
import json
import os
import sys
from pathlib import Path


def select(root, folders, predicate):
    paths = []
    for folder in folders:
        for base, dirs, files in os.walk(root / folder):
            dirs[:] = [d for d in dirs if d != '.git']
            for name in files:
                path = (Path(base) / name).relative_to(root).as_posix()
                if predicate(path):
                    paths.append(path)
    return sorted(paths)


def ee():
    from ee_git import run_bundle as rb
    root = Path('estonia')
    paths = select(root, ['seadused', 'ps'], rb.V.is_provision)
    if len(paths) != 34734:
        raise ValueError(f'expected 34734 EE inputs, got {len(paths)}')
    files = [(p, (root / p).read_bytes()) for p in paths]
    b, stats = rb.build(files, 'glc-p2-ee-gen3-21788ac')
    b.save('out/ee')
    print('ee', len(paths), 'selected,', len(stats), 'emitted')


def require_schema(root):
    files = list((root / 'schema/core').glob('*.txt'))
    if len(files) != 9:
        raise ValueError('export schema/core at the PL pin (expected nine text files)')


def pl(shard):
    require_schema(Path('pl'))
    from pl_prov import run_bundle as rb
    a = rb.adapter
    root = Path('poland')
    paths = select(root, ['.'], a.is_provision)
    chunks = rb.act_chunks([(None, p) for p in paths], 2000)
    if len(chunks) != 74 or not 0 <= shard < len(chunks):
        raise ValueError(f'expected 74 PL shards, got {len(chunks)}; requested {shard}')
    part = [p for _, p in chunks[shard]]
    acts = {a.act_of(p) for p in part}
    readmes = {act: f.read_bytes() for act in acts
               if (f := root / act / 'README.md').is_file()}

    def files(group):
        for p in group:
            data = (root / p).read_bytes()
            yield p, data, a.git_blob_id(data)

    # Mirror run_shard's whole-act collision test even for an isolated shard.
    label = 'run-p4-pl-gen1-e16'
    withhold = set()
    for act in {a.act_of(part[0]), a.act_of(part[-1])}:
        whole = [p for p in paths if a.act_of(p) == act]
        if len(whole) > sum(a.act_of(p) == act for p in part):
            probe, _ = rb.build(list(files(whole)), label, readmes)
            lookup = {n['tree_id']: n['ext']['file'] for n in probe.rows('node')
                      if n['kind'] == 'instrument'}
            withhold.update(lookup[n['tree_id']] for n in probe.rows('node')
                            if n['kind'] == 'provision' and
                            n['ext'].get('identity_pending') == 'address_collision')
    b, stats = rb.build(list(files(part)), label, readmes, withhold=withhold)
    b.save(f'out/pl/s{shard:02d}')
    print('pl', len(part), 'selected,', len(stats), 'emitted')


REQUIRED = {'C01_source_hash', 'C01_text_hash', 'C01_replay_source', 'C03_replay'}


def validate(results):
    active = set()
    failed = []
    for r in results:
        name = r['check']
        if r['den'] > 0:
            active.add(name)
        if not r['ok'] or r['num'] != r['den']:
            failed.append(name)
        print(name, f"{r['num']}/{r['den']}", file=sys.stderr)
        if not r['ok']:
            print(r['examples'], file=sys.stderr)
    if failed or REQUIRED - active:
        raise ValueError(f'failed: {failed}; missing or empty: {sorted(REQUIRED - active)}')


def put_blobs(store, paths):
    h = hashlib.sha256()
    count = 0
    for p in sorted(paths):
        if store.put_file(p) != p.name:
            raise ValueError(f'wrong blob address: {p.name}')
        h.update(p.name.encode('ascii') + b'\n')
        count += 1
    return {'count': count, 'index_sha256': h.hexdigest()}


def check(src, dest):
    from compiler.store import Store
    from glcv.bundle import Bundle
    from glcv.checks import run_all
    b = Bundle.load(str(src))
    validate(run_all(b)[0])
    if dest.exists():
        raise FileExistsError(dest)
    store = Store.init(dest)
    keys = {p.stem: store.put_file(p) for p in (src / 'tables').glob('*.jsonl')}
    tree = store.put_tree(keys)
    tables = store.read_tree(tree)['tables']
    for name, entry in tables.items():
        entry['rows'] = len(b.rows(name))
    blobs = put_blobs(store, (src / 'blobs').iterdir())
    status = store.verify()
    print('store', status, file=sys.stderr)
    if status['bad']:
        raise ValueError('store verification failed')
    m = b.manifest
    pin = m.get('pin') or m['input']['corpus_pin']
    report = dict(source=pin, run=m['run'], implementation=m['implementation'],
                  key_spec=m['key_spec'], tables=tables, blobs=blobs,
                  tree_sha256=tree, bundle_sha256=b.digest())
    print(json.dumps(report, indent=2, sort_keys=True))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='action', required=True)
    sub.add_parser('ee')
    sub.add_parser('pl').add_argument('shard', type=int)
    c = sub.add_parser('check')
    c.add_argument('bundle', type=Path)
    c.add_argument('store', type=Path)
    args = p.parse_args()
    if args.action == 'check':
        sys.path[:0] = ['ee', 'ee/compiler/tests']
        check(args.bundle, args.store)
        return
    sys.path.insert(0, f'{args.action}/compiler/frontends')
    if args.action == 'ee':
        dest = Path('out/ee')
    else:
        dest = Path(f'out/pl/s{args.shard:02d}')
    if dest.exists():
        raise FileExistsError(dest)
    if args.action == 'ee':
        ee()
    else:
        pl(args.shard)


if __name__ == '__main__':
    main()
