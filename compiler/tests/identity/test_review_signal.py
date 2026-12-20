"""The review signal for words that left their address (S4), and the cost of a rebuild.

A provision whose words are no longer at their old address may have moved. A new occurrence
that holds those words at a fresh address is minted as new and flagged same_words_elsewhere:
a signal for a reader, never a link. The signal must survive when the old address is taken
again by other words, and must not fire when every old copy of the words is still in place
or when accepted lineage already accounts for the old provision."""
import time
import unittest

from compiler.ids.canon import hashed_key
from compiler.ids.crosswalk import Crosswalk
from compiler.ids.keys import pexpr_key
from compiler.ids.lineage import Lineage, event
from compiler.ids.registry import Registry
from compiler.ids.resolver import _rebuild, occurrence, resolve
from compiler.ids.tombstone import Tombstones

SPAN = {"text": "d" * 64, "start": 0, "end": 1}


class World:
    def __init__(self, edges=()):
        self.reg = Registry()
        self.cw, self.ts = Crosswalk(self.reg), Tombstones()
        self.w, self.a, self.b = (self.reg.mint(k, "first_seen", "g1")
                                  for k in ("work", "expression", "expression"))
        self.edges = Lineage([event(self.w, self.a, self.b, rel, olds, news, "2021-07-01",
                                    "publisher_marks", SPAN) for rel, olds, news in edges])

    def build(self, gen, version, data, prior=None):
        occs = [occurrence(hashed_key("node", [gen, addr]), addr, pexpr_key(t)) for addr, t in data]
        rows = resolve(self.reg, self.cw, self.edges, self.ts, gen, self.w, version, None, occs,
                       from_version=prior, observed_at="2021-07-02T00:00:00Z")
        return {r["address"]: r for r in rows if r["new_occurrence"]}


class LeftOverWords(unittest.TestCase):
    def step(self, first, second, edges=()):
        w = World(edges)
        return w.build("g1", w.a, first), w.build("g2", w.b, second, w.a)

    def test_signal_with_and_without_reoccupation(self):
        for second in ([("art:c", "currency")], [("art:c", "currency"), ("art:b", "payment")]):
            with self.subTest(reoccupied=len(second) == 2):
                old, new = self.step([("art:b", "currency")], second)
                self.assertEqual(new["art:c"]["outcome"], "new")
                self.assertNotEqual(new["art:c"]["provision_key"], old["art:b"]["provision_key"])
                self.assertIn("same_words_elsewhere", new["art:c"]["flags"])
        self.assertEqual(new["art:b"]["provision_key"], old["art:b"]["provision_key"])
        self.assertEqual(new["art:b"]["outcome"], "retexted")

    def test_no_signal_for_unrelated_words(self):
        _, new = self.step([("art:b", "currency")], [("art:b", "payment"), ("art:c", "place")])
        self.assertEqual(new["art:c"]["flags"], [])

    def test_duplicates_one_copy_left_its_address(self):
        old, new = self.step([("art:b", "currency"), ("art:d", "currency")],
                             [("art:b", "currency"), ("art:d", "payment"), ("art:c", "currency")])
        self.assertIn("same_words_elsewhere", new["art:c"]["flags"])
        self.assertNotIn(new["art:c"]["provision_key"], {r["provision_key"] for r in old.values()})
        self.assertEqual(new["art:b"]["outcome"], "kept")

    def test_duplicates_all_copies_in_place_is_an_addition(self):
        _, new = self.step([("art:b", "currency"), ("art:d", "currency")],
                           [("art:b", "currency"), ("art:d", "currency"), ("art:c", "currency")])
        self.assertEqual((new["art:c"]["outcome"], new["art:c"]["flags"]), ("new", []))

    def test_accepted_edge_carries_and_uses_up_the_words(self):
        old, new = self.step([("art:b", "currency")],
                             [("art:b", "payment"), ("art:c", "currency"), ("art:e", "currency")],
                             [("renumbered", ["art:b"], ["art:c"])])
        self.assertEqual(new["art:c"]["provision_key"], old["art:b"]["provision_key"])
        self.assertEqual((new["art:c"]["basis"], new["art:c"]["flags"]), ("lineage_renumbered", []))
        self.assertNotEqual(new["art:b"]["provision_key"], old["art:b"]["provision_key"])
        self.assertEqual((new["art:e"]["outcome"], new["art:e"]["flags"]), ("new", []))

    def test_signal_in_a_later_build_of_the_version(self):
        w = World()
        old = w.build("g1", w.a, [("art:b", "currency"), ("art:d", "place")])
        w.build("g2", w.b, [("art:b", "payment"), ("art:d", "place")], w.a)
        new = w.build("g3", w.b, [("art:b", "payment"), ("art:d", "place"), ("art:c", "currency"),
                                  ("art:f", "notice")], w.a)
        self.assertEqual(new["art:c"]["flags"], ["not_in_earlier_build", "same_words_elsewhere"])
        self.assertEqual(new["art:f"]["flags"], ["not_in_earlier_build"])
        self.assertNotIn(new["art:c"]["provision_key"], {r["provision_key"] for r in old.values()})


class RebuildCost(unittest.TestCase):
    def test_eight_thousand_occurrences(self):
        n = 8000
        words = [pexpr_key("words %d" % (i // 3 if i < 30 else i)) for i in range(n)]
        prior = {"p:%d" % i: {"occurrence": hashed_key("node", ["g1", i]), "address": "art:%d" % i,
                              "pexpr": words[i], "label": None} for i in range(n)}
        occs = [occurrence(hashed_key("node", ["g2", i]), "art:%d" % i, words[i]) for i in range(n)]
        best = None
        for _ in range(3):
            t = time.perf_counter()
            plan, free, todo = _rebuild(prior, occs)
            t = time.perf_counter() - t
            best = t if best is None else min(best, t)
        self.assertEqual((len(plan), len(free), len(todo)), (n, 0, 0))
        self.assertEqual({p["outcome"] for p in plan.values()}, {"kept"})
        self.assertLess(best, 2.0, "a rebuild of 8,000 provisions took %.2f s" % best)

    def test_sibling_words_are_still_marked(self):
        a, b = pexpr_key("same"), pexpr_key("other")
        prior = {"p:%d" % i: {"occurrence": hashed_key("node", ["g1", i]), "address": "x:%d" % i,
                              "pexpr": w, "label": None} for i, w in enumerate([a, a, b])}
        occs = [occurrence(hashed_key("node", ["g2", i]), "y:%d" % i, w) for i, w in enumerate([a, a, b])]
        plan, free, todo = _rebuild(prior, occs)
        self.assertEqual(sorted(p["outcome"] for p in plan.values()), ["ambiguous", "ambiguous", "moved"])
        moved = [p for p in plan.values() if p["outcome"] == "moved"][0]
        self.assertEqual((moved["key"], moved["flags"]), ("p:2", []))


if __name__ == "__main__":
    unittest.main()
