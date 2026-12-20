"""Step 0 acceptance on the hard cases: A two clean runs give identical rows, C a parser change keeps the keys."""
import json

import pytest

from compiler.ids.canon import hashed_key
from compiler.ids.lineage import event
from compiler.ids.resolver import occurrence, resolve

from .test_resolver import T, World, keys

EV = {"review": "fixture"}
ACT = [("art:1", "one"), ("art:2", "two"), ("art:3", "three")]


def snap(a):
    return json.dumps([a.reg.snapshot(), a.x.alias_snapshot(), a.x.snapshot(), a.lin.snapshot(), a.tomb.snapshot()],
                      sort_keys=True, default=str)


def order(items, flip):
    return items[::-1] if flip else items


def correction(flip=False):
    a = World(); first = a.build("g1", ACT)
    again = a.build("g2", order([("art:1", "one"), ("art:2", "two, corrected"), ("art:3", "three")], flip),
                    version=a.v2, from_version=a.v1)
    assert keys(again) == keys(first)
    return a, again


def seven(flip=False):
    a = World(); out = []
    pairs = [(a.w, a.v1)] + [(a.reg.mint("work", "first_seen", "g1"), a.reg.mint("expression", "first_seen", "g1"))
                             for _ in range(6)]
    for w, v in pairs:
        occs = [occurrence(hashed_key("node", ["ee", w, 1]), "para:16", hashed_key("pexpr", ["the same words"]))]
        out += resolve(a.reg, a.x, a.lin, a.tomb, "g1", w, v, None, occs, observed_at=T)
    assert len({r["provision_key"] for r in out}) == 7
    return a, out


def two_forms(flip=False):
    a = World(); first = a.build("g1", ACT, tree="xml", rendition=hashed_key("rendition", ["xml"]))
    again = a.build("g1", order(ACT, flip), tree="pdf", rendition=hashed_key("rendition", ["pdf"]))
    assert keys(again) == keys(first)
    return a, again


def renumbered(flip=False):
    a = World(); first = keys(a.build("g1", ACT))
    a.lin.add(event(a.w, a.v1, a.v2, "renumbered", ["art:2"], ["art:2a"], "2021-07-01", "reader_confirmed", EV))
    again = a.build("g2", order([("art:1", "one"), ("art:2a", "two, reworded"), ("art:3", "three")], flip),
                    version=a.v2, from_version=a.v1)
    assert keys(again)["art:2a"] == first["art:2"]
    return a, again


def split(flip=False):
    a = World(); first = keys(a.build("g1", ACT))
    a.lin.add(event(a.w, a.v1, a.v2, "split", ["art:3"], ["art:3a", "art:3b"], "2021-07-01", "reader_confirmed", EV))
    again = a.build("g2", order([("art:1", "one"), ("art:2", "two"), ("art:3a", "thr"), ("art:3b", "ee")], flip),
                    version=a.v2, from_version=a.v1)
    got = keys(again)
    assert got["art:3a"] != got["art:3b"] and not {got["art:3a"], got["art:3b"]} & set(first.values())
    assert first["art:3"] in json.dumps(a.tomb.snapshot(), default=str)
    return a, again


def duplicate(flip=False):
    items = [("art:1", "one", "1"), ("art:5~1", "first five", "5"), ("art:5~2", "second five", "5")]
    a = World(); first = keys(a.build("g1", items)); again = a.build("g2", order(items, flip))
    assert keys(again) == first and first["art:5~1"] != first["art:5~2"]
    return a, again


def unlabelled(flip=False):
    items = [("art:1", "one", "1"), ("art:1/p:_1", "no label", None), ("art:1/p:_2", "none here either", None)]
    a = World(); first = keys(a.build("g1", items)); again = a.build("g2", order(items, flip))
    assert keys(again) == first and len(set(first.values())) == 3
    return a, again


CASES = [correction, seven, two_forms, renumbered, split, duplicate, unlabelled]


@pytest.mark.parametrize("case", CASES, ids=lambda f: f.__name__)
def test_a_two_clean_runs_give_identical_rows(case):
    (a1, r1), (a2, r2), (a3, r3) = case(), case(), case(True)
    assert snap(a1) == snap(a2) and r1 == r2
    assert keys(r3) == keys(r1) and a3.reg.snapshot() == a1.reg.snapshot()      # input order changes no key


def test_c_a_parser_change_keeps_every_key_whose_words_are_unchanged():
    items = ACT + [("art:5~1", "first five", "5"), ("art:5~2", "second five", "5"), ("art:6/p:_1", "no label", None)]
    a = World(); first = a.build("g1", items, tree="parser-1"); rows = len(a.reg.rows)
    moved = [("part:1/" + it[0].replace("p:_1", "p:_2"),) + it[1:] for it in items][::-1]
    again = a.build("g2", moved, tree="parser-2")
    by_words = lambda rs: {r["pexpr"] if "pexpr" in r else i: r["provision_key"] for i, r in enumerate(rs)}
    assert sorted(r["provision_key"] for r in again) == sorted(r["provision_key"] for r in first)
    assert {keys(again)["part:1/" + k.replace("p:_1", "p:_2")] == v for k, v in keys(first).items()} == {True}
    assert len(a.reg.rows) == rows
