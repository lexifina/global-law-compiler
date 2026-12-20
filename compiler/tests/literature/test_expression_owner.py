"""IFLA FRBR group 1, AST table 17: a document expression has one work.

Test the publication boundary, not the spelling of provisional version labels.
Shared provision text (e:) does not imply shared document identity (x:).
"""
import unittest

import pytest

from compiler.ids import manifest
from compiler.ids.canon import IdentityError, hashed_key
from compiler.ids.crosswalk import Crosswalk
from compiler.ids.lineage import Lineage, event
from compiler.ids.registry import Registry
from compiler.ids.resolver import occurrence, resolve
from compiler.ids.tombstone import Tombstones


def publish(mode, samples=None):
    reg = Registry()
    a, b = [reg.mint("work", "first_seen", 1) for _ in range(2)]
    x, y, z = [reg.mint("expression", "first_seen", 1) for _ in range(3)]
    cw, lin, tomb = Crosswalk(reg), Lineage(), Tombstones()
    if samples is None:
        samples = [(hashed_key("node", [i]), hashed_key("pexpr", ["same"])) for i in (1, 2)]
    for (work, version), (node, words) in zip(((a, x), (b, x if mode == "reuse" else y)),
                                             samples, strict=True):
        resolve(reg, cw, lin, tomb, 1, work, version, None,
                [occurrence(node, "art:1", words)])
    if mode != "reuse":
        # A registered future version need not yet have any occurrence rows.
        lin.add(event(a, y if mode == "foreign_from" else x,
                      y if mode == "foreign_to" else z,
                      "renumbered", ["art:1"], ["art:2"], "2020-01-01",
                      "reader_confirmed", {"review": "fixture"}))
    return manifest.build(1, {"registry": reg.snapshot(), "aliases": cw.alias_snapshot(),
                              "occurrences": cw.snapshot(), "lineage": lin.snapshot(),
                              "tombstones": tomb.snapshot()})


class ExpressionOwner(unittest.TestCase):
    def test_shared_words_and_future_version(self):
        self.assertEqual(publish("control")["occurrence_rows"], 2)

    def test_wrong_work(self):
        for mode in ("reuse", "foreign_from", "foreign_to"):
            with self.subTest(mode=mode), self.assertRaises(IdentityError):
                publish(mode)


def successor(mode, samples=None):
    """Publish g1, then extend it. The stores are cumulative, not per-generation."""
    reg = Registry()
    a, b = [reg.mint("work", "first_seen", 1) for _ in range(2)]
    x, y, z = [reg.mint("expression", "first_seen", 1) for _ in range(3)]
    cw, lin = Crosswalk(reg), Lineage()
    if samples is None:
        samples = [(hashed_key("node", [i]), hashed_key("pexpr", ["shared"])) for i in (1, 2)]

    def add(generation, work, version):
        node, words = samples[generation - 1]
        resolve(reg, cw, lin, Tombstones(), generation, work, version, None,
                [occurrence(node, "art:1", words)])

    def edge(work, start, end):
        lin.add(event(work, start, end, "renumbered", ["art:2"], ["art:3"],
                      "2020-01-01", "reader_confirmed", {"review": "fixture"}))

    def stores():
        return {"registry": reg.snapshot(), "aliases": cw.alias_snapshot(),
                "occurrences": cw.snapshot(), "lineage": lin.snapshot(),
                "tombstones": Tombstones().snapshot()}

    add(1, a, x)
    if mode in ("expected_future", "wrong_future", "wrong_edge", "chain"):
        edge(a, x, y)
    first = stores()
    old = manifest.build(1, first)
    if mode == "repeat":
        add(2, a, x)
    elif mode == "wrong_repeat":
        add(2, b, x)
    elif mode in ("expected_future", "wrong_future"):
        add(2, a if mode == "expected_future" else b, y)
    elif mode in ("chain", "wrong_edge"):
        edge(a if mode == "chain" else b, y, z)
    elif mode in ("prior_unseen", "wrong_prior"):
        add(2, b, y)
        # New side only. Exercise the reader on input not emitted by resolve.
        rows = cw.occurrences
        rows[-1]["from_version"] = x if mode == "wrong_prior" else z
        cw = Crosswalk(reg, occurrences=rows)
    else:
        raise ValueError(mode)
    second = stores()
    new = manifest.build(2, second, old, first)
    manifest.check(new, second, old, first)
    return new


class ExpressionHistory(unittest.TestCase):
    def test_consistent_history(self):
        for mode in ("repeat", "expected_future", "chain", "prior_unseen"):
            with self.subTest(mode=mode):
                self.assertEqual(successor(mode)["generation"], 2)

    def test_conflicting_history(self):
        for mode in ("wrong_repeat", "wrong_future", "wrong_edge", "wrong_prior"):
            with self.subTest(mode=mode), self.assertRaises(IdentityError):
                successor(mode)


class ExpressionReader(unittest.TestCase):
    def test_resealed_lineage(self):
        """Recompute both digests; a byte mismatch must not cause the rejection."""
        from hashlib import sha256

        reg = Registry()
        a, b = [reg.mint("work", "first_seen", 1) for _ in range(2)]
        x, y, z = [reg.mint("expression", "first_seen", 1) for _ in range(3)]
        cw = Crosswalk(reg)
        resolve(reg, cw, Lineage(), Tombstones(), 1, a, x, None,
                [occurrence(hashed_key("node", [1]), "art:1", hashed_key("pexpr", ["same"]))])
        stores = {"registry": reg.snapshot(), "aliases": cw.alias_snapshot(),
                  "occurrences": cw.snapshot(), "lineage": b"",
                  "tombstones": Tombstones().snapshot()}
        base = manifest.build(1, stores)
        for source in (y, x):
            with self.subTest(foreign=source == x):
                lin = Lineage()
                lin.add(event(b, source, z, "renumbered", ["art:1"], ["art:2"],
                              "2020-01-01", "reader_confirmed", {"review": "fixture"}))
                blob = lin.snapshot()
                changed = dict(stores, lineage=blob)
                doc = dict(base, lineage_rows=1, lineage_snapshot=sha256(blob).hexdigest())
                doc["manifest_id"] = manifest.manifest_key(doc)
                if source == y:
                    self.assertEqual(doc, manifest.build(1, changed))
                    manifest.check(doc, changed)
                else:
                    with self.assertRaises(IdentityError):
                        manifest.check(doc, changed)
