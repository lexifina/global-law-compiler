"""Vendored copy of verification/legislative/positions.py at origin/glc-verify3 2c34e1e (the verifier's
direct per-position observer), used unchanged below this docstring by test_members.py and by the build's
own pre-freeze run. The verifier's copy is the authority; this copy only lets the family's tests run
the same observation before a pin."""
# original docstring: Direct observations for an LP2 sample shard, not an acceptance profile.  Supply independently inventoried reading positions (excluding alternate files), not a list derived from the member map. Each is (unit-relative path, raw bytes, independently normalized bytes). Keep null ids in the caller's samp
from collections import Counter, defaultdict
from hashlib import sha256
from types import MappingProxyType
from typing import NamedTuple

from glcv.checks import Index, segs


class Member(NamedTuple):
    position: int
    path: str
    acquisition: str
    raw_hash: str
    text_hash: str
    size: int
    duplicate_index: int
    nodes: tuple


class Observation(NamedTuple):
    route: str
    tree: str
    root: str
    members: tuple


def need(condition, *facts):
    if not condition:
        raise ValueError(facts)


def plain(n):
    for s in n['segments']:
        need(isinstance(s, (list, tuple)) and len(s) in (3, 4), 'plain span', n['node_key'])
    for h, lo, hi, role in segs(n):
        need(role is None and type(lo) is int and type(hi) is int, 'span type', n['node_key'])
        yield h, lo, hi


def walk(ix, tid, root, members):
    """Account for every nonroot extent by position, not blob address."""
    rk = root['node_key']
    seen, pieces, bounds = {rk}, defaultdict(list), {}

    def visit(parent, pos=None, low=0, high=None):
        last, end = 0, low
        for order, n in enumerate(ix.children.get(parent, ()), 1):
            k, ext = n['node_key'], n['ext']
            p = ext['member']
            need(k and k not in seen and n['tree_id'] == tid, 'node owner', k)
            seen.add(k)
            need(type(n['ord']) is int and n['ord'] == order, 'order', k)
            need(type(p) is int and 1 <= p <= len(members), 'position', k)
            need(p >= last and (pos is None or p == pos), 'member order', k)
            if p != last and pos is None:
                end = 0
            row = members[p-1]
            need(ext.get('file', row['file']) == row['file'], 'file', k)
            (h, lo, hi), = plain(n)
            data = ix.text_bytes(h)
            need(h == row['text_sha256'] and end <= lo < hi <= len(data)
                 and (high is None or hi <= high), 'range', k)
            data[lo:hi].decode('utf-8')
            last, end = p, hi
            bounds[k] = (lo, hi)
            visit(k, p, lo, hi)
            for text, a, b in ix.own_pieces(n):
                need(h == text and lo <= a < b <= hi, 'own extent', k)
                pieces[p].append((a, b))

    visit(rk)
    keys, leaves, shape = defaultdict(list), defaultdict(list), defaultdict(list)
    for n in ix.tree_nodes[tid]:
        k = n['node_key']
        need(k in seen, 'unreachable', k)
        if k != rk:
            p = n['ext']['member']
            lo, hi = bounds[k]
            keys[p].append(k)
            if not ix.children.get(k):
                leaves[p].append([k, lo, hi])
            shape[p].append((k, n['parent_key'], n['ord'], n.get('kind'), lo, hi))
    for p, row in enumerate(members, 1):
        need(keys[p] == row['node_keys'] and leaves[p] == row['leaf_spans'], 'map', tid, p)
        need(all(type(v) is int for _, *span in row['leaf_spans'] for v in span), 'leaf', p)
        data, end = ix.text_bytes(row['text_sha256']), 0
        for a, b in sorted(pieces[p]):
            need(end <= a and not data[end:a].decode().strip(), 'replay', tid, p, end, a)
            end = b
        need(not data[end:].decode().strip(), 'tail', tid, p, end)
        yield tuple(shape[p])


def _observe(inv, rows, stores):
    by_id, indexes, tids = defaultdict(list), {}, set()
    for row in rows:
        by_id[row['id']].append(row)
    need(inv and set(inv) == set(by_id), 'sample join', set(inv) ^ set(by_id))
    need('emit' in stores and stores.keys() <= {'emit', 'held'}, 'store routes')
    for route, store in stores.items():
        held = route == 'held'
        need(store.manifest.get('held', False) is held, 'route flag', route)
        if held:
            need(store.manifest.get('releasable') is False, 'held release')
        need(not store.rows('notread'), 'review unread records separately')
        ix = indexes[route] = Index(store)
        need(not ix.dup_keys and len(ix.acq) == len(store.rows('acquisition')) and
             len(ix.texts) == len(store.rows('text')) and len(ix.trees) == len(store.rows('tree')),
             'table multiplicity', route)
        need(not tids.intersection(ix.trees) and ix.trees.keys() == ix.tree_nodes.keys(),
             'tree ownership', route)
        tids.update(ix.trees)
    snapshots, acquisitions, paths = {}, set(), set()
    for uid, inventory in inv.items():
        mapped = sorted(by_id[uid], key=lambda row: row['position'])
        route, tid = mapped[0]['route'], mapped[0]['tree_id']
        need(route in indexes and tid and tid in tids, 'missing or shared tree', uid)
        tids.remove(tid)
        ix = indexes[route]
        key = ix.trees[tid]['root_key']
        root = ix.by_key[key]
        e = root['ext']
        need(key and root['tree_id'] == tid and root['parent_key'] is None and
             e['unit'] + '/' + e['act'] == uid, 'root', uid)
        need(type(root['ord']) is int and root['ord'] == 1, 'root order', uid)
        need(all(type(p) is int for p in e['members']) and
             e['members'] == list(range(1, len(inventory)+1)), 'root positions', uid)
        bindings, expected, counts = [], [], Counter()
        for p, ((path, raw, text), r) in enumerate(zip(inventory, mapped, strict=True), 1):
            need(r['route'] == route and r['tree_id'] == tid and r['read'] is True,
                 'route or unread', uid, p)
            need(type(r['position']) is int and r['position'] == p and r['path'] == path and
                 r['file'] == path.rsplit('/', 1)[-1], 'path binding', uid, p)
            aid = r['acquisition']
            unit_path = (e['unit'], path)
            need(aid and aid not in acquisitions and unit_path not in paths, 'alias', uid, p)
            acquisitions.add(aid)
            paths.add(unit_path)
            source, h = (sha256(x).hexdigest() for x in (raw, text))
            a = ix.acq[aid]
            need((a['holding'], a['path']) == unit_path and
                 a['source_sha256'] == r['source_sha256'] == source, 'acquisition', uid, p)
            need(type(r['bytes']) is int and r['bytes'] == len(raw) and ix.b.blobs[source] == raw,
                 'source', uid, p)
            need(r['text_sha256'] == h and h in ix.texts and ix.text_bytes(h) == text,
                 'normalized', uid, p)
            text.decode('utf-8')
            need(type(r['duplicate_index']) is int and r['duplicate_index'] == counts[h],
                 'duplicate index', uid, p)
            expected.append((h, 0, len(text)))
            bindings.append((p, path, aid, source, h, len(text), counts[h]))
            counts[h] += 1
        need(list(plain(root)) == expected, 'root spans', uid)
        shapes = walk(ix, tid, root, mapped)
        slots = tuple(Member(*b, s) for b, s in zip(bindings, shapes, strict=True))
        snapshots[uid] = Observation(route, tid, key, slots)
    need(not tids, 'unmapped trees', tids)
    return MappingProxyType(snapshots)


def observe(inv, rows, stores):
    """Return immutable evidence, stopping on any unsupported or missing link."""
    try:
        return _observe(inv, rows, stores)
    except (KeyError, TypeError, AttributeError, IndexError, RecursionError) as exc:
        raise ValueError('incomplete position evidence', str(exc)) from exc


def compare(a, b):
    """Count identical positions once; a held tree never increments emitted."""
    need(a and a.keys() == b.keys(), 'empty or different sample')
    for uid in a:
        need(a[uid] == b[uid], 'position drift', uid)
    ids, positions, size = Counter(), Counter(), 0
    for snapshot in a.values():
        ids[snapshot.route] += 1
        positions[snapshot.route] += len(snapshot.members)
        size += sum(m.size for m in snapshot.members)
    return dict(ids=len(a), positions=positions.total(), emitted=ids['emit'], held=ids['held'],
                emitted_positions=positions['emit'], held_positions=positions['held'],
                normalized_bytes=size)

