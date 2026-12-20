"""Retained release closure: exercise real snapshot bytes through both cores."""
import tempfile
import unittest
from hashlib import sha256
from pathlib import Path

try:
    import compiler.ids.manifest as manifest
    from compiler.ids.canon import hashed_key
    from compiler.ids.crosswalk import Crosswalk, alias
    from compiler.ids.lineage import Lineage, event
    from compiler.ids.registry import Registry, is_successor
    from compiler.ids.resolver import occurrence, resolve
    from compiler.ids.tombstone import Tombstones, tombstone
    from compiler.store import Store, StoreError
    from compiler.tests.store.helpers import make_manifest
except ModuleNotFoundError as exc:
    raise unittest.SkipTest("needs both cores and identity manifest: " + str(exc))


STORES = dict(registry="registry", aliases="alias", occurrences="occurrence",
              lineage="lineage", tombstones="tombstone")
NOW = "2026-12-10T00:00:00Z"


def snapshots(fault=None):
    reg, lin, tomb = Registry(), Lineage(), Tombstones()
    cw = Crosswalk(reg)
    w = reg.mint("work", "first_seen", "g1")
    first, last = [reg.mint("expression", "first_seen", "g1") for _ in range(2)]
    for i, (address, version) in enumerate([("a1", first), ("a2", last)]):
        item = occurrence(hashed_key("node", [i]), address, hashed_key("pexpr", ["text"]))
        rows = resolve(reg, cw, lin, tomb, "g1", w, version, None, [item], observed_at=NOW)
    h = "01" * 32
    cw.add_alias(alias("publisher", "eli", "act/1/a2", rows[0]["provision_key"],
                       {"text": h, "start": 0, "end": 2}))
    for left, right, a, b in [(first, last, "a1", "missing" if fault == "gap" else "a2")] + (
            [(last, first, "a2", "a1")] if fault == "cycle" else []):
        lin.add(event(w, left, right, "renumbered", [a], [b], "2021-07-01", "reader_confirmed",
                      {"review": "fixture"}))
    tomb.add(tombstone("02" * 32, "source", "2021-01-01", NOW, "publisher", "publisher_removed", None, False))
    return dict(registry=reg.snapshot(), aliases=cw.alias_snapshot(), occurrences=cw.snapshot(),
                lineage=lin.snapshot(), tombstones=tomb.snapshot())


def pins(identity):
    return {name: identity[stem + "_snapshot"] for name, stem in STORES.items()}


def install(store, generation, identity, data, omit=None):
    m = make_manifest(store, generation, {"u": generation})
    m.update(identity=identity, resolver_version=identity["resolver_version"])
    for name, raw in data.items():
        if name != omit:
            assert store.put_blob(raw) == pins(identity)[name]
    store.stage_release(m, successor=is_successor)
    store.sign_off(generation, "fixture-verifier", "synthetic release")
    store.promote(generation, successor=is_successor)


class Closure(unittest.TestCase):
    def setUp(self):
        root = tempfile.TemporaryDirectory(dir=".")
        self.addCleanup(root.cleanup)
        self.store = Store.init(Path(root.name) / "fixture")
        self.data = snapshots()
        self.identity = manifest.build("g1", self.data)

    def test_incomplete(self):
        with self.assertRaises(StoreError):
            install(self.store, "g1", self.identity, self.data, omit="aliases")

    def test_complete(self):
        install(self.store, "g1", self.identity, self.data)
        roots = pins(self.identity)
        for name, key in roots.items():
            self.assertEqual(sha256(self.store.read_blob(key)).hexdigest(), key)
        plan = self.store.gc(grace_seconds=0, dry_run=True)
        self.assertFalse([k for k in roots if roots[k] in plan["removed"]])

    def test_retained_rollback(self):
        # Force distinct pins in all three releases. Accidentally rooting just
        # the current manifest must not save the other retained tombstones.
        data, prior, old = self.data, None, None
        histories = []
        for i, gen in enumerate(('g1', 'g2', 'g3')):
            tomb = Tombstones.from_blob(data['tombstones'])
            tomb.add(tombstone(f'{i+3:02x}' * 32, 'source', '2021-01-01', NOW,
                               'publisher', 'publisher_removed', None, False))
            data = dict(data, tombstones=tomb.snapshot())
            ident = manifest.build(gen, data, prior, old)
            install(self.store, gen, ident, data)
            histories.append((pins(ident), data))
            prior, old = ident, data
        unrelated = self.store.put_blob(b'unreferenced object')
        self.store.rollback(successor=is_successor)
        self.assertEqual([r['release'] for r in self.store.generations()], ['g2', 'g3'])
        removed = set(self.store.gc(grace_seconds=0)['removed'])
        self.assertIn(unrelated, removed)
        self.assertIn(histories[0][0]['tombstones'], removed)
        for hashes, data in histories[1:]:
            for name, key in hashes.items():
                self.assertNotIn(key, removed)
                self.assertEqual(self.store.read_blob(key), data[name])
        self.assertEqual(self.store.rollback(successor=is_successor)['current']['release'], 'g3')


def graph_issues(stores):
    """For a closed publication with all addresses, check active accepted rows only."""
    from collections import defaultdict, deque
    import json
    occurrences = [json.loads(x) for x in stores['occurrences'].splitlines()]
    available = {(o['work'], o['version'], o['address']) for o in occurrences}
    rows = [json.loads(x) for x in stores['lineage'].splitlines()]
    dead = {r['supersedes'] for r in rows if r['state'] == 'accepted'}
    edges, incoming, issues = defaultdict(set), defaultdict(int), set()
    for r in rows:
        if r['state'] != 'accepted' or r['event_id'] in dead:
            continue
        left, right = [(r['work'], r[k]) for k in ('from_version', 'to_version')]
        for v, field in ((left, 'predecessors'), (right, 'successors')):
            if any((*v, a) not in available for a in r[field]):
                issues.add('dangling')
        if right not in edges[left]:
            incoming.setdefault(left, 0)
            incoming[right] += 1
            edges[left].add(right)
    queue = deque(k for k, d in incoming.items() if not d)
    while queue:
        for v in edges[queue.popleft()]:
            incoming[v] -= 1
            if not incoming[v]:
                queue.append(v)
    if any(incoming.values()):
        issues.add('cycle')
    return issues


class AddressClosure(unittest.TestCase):
    def test_closed(self):
        self.assertEqual(graph_issues(snapshots()), set())

    def test_new_address(self):
        self.assertEqual(graph_issues(snapshots('gap')), {'dangling'})

    def test_two_version_cycle(self):
        self.assertEqual(graph_issues(snapshots('cycle')), {'cycle'})


class ReleaseClosure(unittest.TestCase):
    def test_cycle_at_publication(self):
        with self.assertRaises(manifest.IdentityError) as caught:
            manifest.build('g1', snapshots('cycle'))
        self.assertEqual(caught.exception.code, 'lineage_cycle')

    def test_complete_publication(self):
        # Independent declaration: enumerate versions from the occurrence rows,
        # not the lineage under test. Both versions are fully loaded here.
        import json
        for fault in (None, 'gap'):
            data = snapshots(fault)
            versions = {(r['work'], r['version']) for r in
                        map(json.loads, data['occurrences'].splitlines())}
            self.assertEqual(len(versions), 2)
            partial = manifest.build('g1', data)
            for stage, args in ((manifest.build, ('g1', data)),
                                (manifest.check, (partial, data))):
                with self.subTest(fault=fault, stage=stage.__name__):
                    if not fault:
                        stage(*args, complete=sorted(versions))
                        continue
                    with self.assertRaises(manifest.IdentityError) as caught:
                        stage(*args, complete=sorted(versions))
                    self.assertEqual(caught.exception.code, 'lineage_endpoint_absent')
