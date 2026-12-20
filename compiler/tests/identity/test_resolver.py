"""The resolver: keys are carried by words and address, never by position or input order.
Each test builds its own small world; a refusal is checked by its code."""
import pytest

from compiler.ids.canon import IdentityError, hashed_key
from compiler.ids.crosswalk import Crosswalk
from compiler.ids.lineage import Lineage
from compiler.ids.registry import Registry
from compiler.ids.resolver import RESOLVER_VERSION, occurrence, resolve
from compiler.ids.tombstone import Tombstones

T = "2026-12-15T00:00:00Z"


class World:
    def __init__(self):
        self.reg = Registry()
        self.w, self.v1, self.v2 = [self.reg.mint(k, "first_seen", "g1") for k in ("work", "expression", "expression")]
        self.x, self.lin, self.tomb = Crosswalk(self.reg), Lineage(), Tombstones()

    def build(self, gen, items, version=None, **kw):
        """items: (address, words) or (address, words, label); node keys come from the tree name."""
        tree = kw.pop("tree", "tree-" + gen)
        occs = [occurrence(hashed_key("node", [tree, i + 1]), it[0], hashed_key("pexpr", [it[1]]),
                           it[2] if len(it) > 2 else None) for i, it in enumerate(items)]
        return resolve(self.reg, self.x, self.lin, self.tomb, gen, self.w, version or self.v1,
                       kw.pop("rendition", None), occs, observed_at=T, **kw)


def keys(rows):
    return {r["address"]: r["provision_key"] for r in rows if r["address"] is not None}


def outcomes(rows):
    return sorted((r["address"] or r["old_address"], r["outcome"]) for r in rows)


ACT = [("art:1", "one"), ("art:2", "two"), ("art:3", "three")]


def test_first_build_mints_and_a_rebuild_keeps_every_key():
    a = World()
    first = a.build("g1", ACT)
    assert [r["outcome"] for r in first] == ["new"] * 3 and len(set(keys(first).values())) == 3
    rows = len(a.reg.rows)
    again = a.build("g2", ACT)
    assert keys(again) == keys(first) and {r["outcome"] for r in again} == {"kept"}
    assert len(a.reg.rows) == rows                      # a rebuild mints nothing


def test_the_same_words_keep_the_key_when_the_parser_moves_the_node():
    a = World()
    first = keys(a.build("g1", ACT))
    again = a.build("g2", [("art:1", "one"), ("part:1/art:2", "two"), ("art:3", "three")])
    assert outcomes(again) == [("art:1", "kept"), ("art:3", "kept"), ("part:1/art:2", "moved")]
    assert keys(again)["part:1/art:2"] == first["art:2"]


def test_counted_addresses_shifted_by_one_keep_the_keys_of_their_words():
    a = World()
    first = keys(a.build("g1", [("p:_1", "one"), ("p:_2", "two"), ("p:_3", "three")]))
    again = a.build("g2", [("p:_1", "zero"), ("p:_2", "one"), ("p:_3", "two"), ("p:_4", "three")])
    got = keys(again)
    assert (got["p:_2"], got["p:_3"], got["p:_4"]) == (first["p:_1"], first["p:_2"], first["p:_3"])
    assert got["p:_1"] not in first.values()
    assert [r["flags"] for r in again if r["address"] == "p:_1"] == [["not_in_earlier_build"]]


def test_equal_words_at_new_addresses_stay_open_and_are_given_no_key():
    a = World()
    first = keys(a.build("g1", [("p:_1", "same"), ("p:_2", "same"), ("p:_3", "other")]))
    again = a.build("g2", [("q:_1", "same"), ("q:_2", "same"), ("p:_3", "other")])
    open_ = [r for r in again if r["outcome"] == "ambiguous"]
    assert len(open_) == 2 and all(r["provision_key"] is None and r["flags"] == ["review"] for r in open_)
    assert all(r["candidates"] == sorted([first["p:_1"], first["p:_2"]]) for r in open_)
    assert [r["outcome"] for r in again if r["address"] is None] == []      # candidates are not missing
    assert a.x.unsettled("g2") == open_


def test_equal_words_at_the_same_addresses_are_kept():
    a = World()
    first = keys(a.build("g1", [("p:_1", "same"), ("p:_2", "same")]))
    assert keys(a.build("g2", [("p:_2", "same"), ("p:_1", "same")])) == first


def test_one_key_claimed_by_two_occurrences_stays_open():
    a = World()
    first = keys(a.build("g1", [("p:_1", "same")]))
    again = a.build("g2", [("q:_1", "same"), ("q:_2", "same")])
    assert [(r["outcome"], r["provision_key"], r["candidates"]) for r in again] == \
        [("ambiguous", None, [first["p:_1"]])] * 2
