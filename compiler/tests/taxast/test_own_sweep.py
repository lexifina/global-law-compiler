"""FLAG-1 / FLAG-20122: own segments are disjoint across the whole tree, not only parent-child."""
import pytest

from compiler.frontends.taxast import importer
from .test_flags import doc_of, nd, rt


def owned(r):
    return [(s[1], s[2]) for n in r["nodes"] if n["quality"] == "ok"
            for s in n["segments"] if s[3] == "own" and s[1] < s[2]]


def disjoint(iv):
    iv = sorted(iv)
    return all(iv[k][1] <= iv[k + 1][0] for k in range(len(iv) - 1))


def test_two_roots_same_bytes():
    src = b"Art 1"
    r = rt(doc_of([nd("A", "Art 1", dict(start=0, end=5)), nd("A~2", "Art 1", dict(start=0, end=5))], src), src)
    assert owned(r) == []
    assert [n["segments"][0][3] for n in r["nodes"][1:]] == ["overlap", "overlap"]
    assert all(n["quality"] == "parse_partial" for n in r["nodes"][1:])
    assert sum(w == "own_overlap" for _, w in r["faults"]) == 2
    assert not r["tree"]["counters"]["eligible"] and r["tree"]["counters"]["structural"] == 2


def test_siblings_same_span_under_parent():
    # de/erbstg_1974___10.json: S1 and S1~2 both [170,1537)
    src = b"P x. Art 1 a. Art 1 b."
    r = rt(doc_of([nd("P", "P x.", dict(start=0, end=4)),
                   nd("S1", "Art 1 a. Art 1 b.", dict(start=5, end=22), parent="P", kind="subsection"),
                   nd("S1~2", "Art 1 a. Art 1 b.", dict(start=5, end=22), parent="P", kind="subsection")], src), src)
    assert disjoint(owned(r)) and owned(r) == [(0, 4)]


def test_partial_overlap_unrelated_paths():
    src = b"Art 1 one two. Art 2 three."
    r = rt(doc_of([nd("A", "Art 1 one two.", dict(start=0, end=14)),
                   nd("B", "two. Art 2 three.", dict(start=10, end=27), num="2")], src), src)
    assert owned(r) == []


def test_heading_inside_parent_is_evidence_only():
    raw = b"Art 1 Scope. Income is taxed."
    n = nd("A", raw.decode(), dict(start=0, end=len(raw)))
    n["title"] = "Scope."
    r = rt(doc_of([n], raw), raw)
    h = [x for x in r["nodes"] if x["kind"] == "heading"][0]
    assert h["quality"] == "ok" and h["segments"][0][3] == "evidence"
    assert owned(r) == [(0, len(raw))] and r["tree"]["counters"]["eligible"]


def test_grandparent_holding_grandchild_is_envelope():
    src = b"Art 1 (1) (a) tax."
    r = rt(doc_of([nd("A", "Art 1 (1) (a) tax.", dict(start=0, end=18)),
                   nd("A/1", "(1)", dict(start=6, end=9), parent="A", kind="subsection"),
                   nd("A/1/a", "(a) tax.", dict(start=10, end=18), parent="A/1", kind="item")], src), src)
    roles = [x["segments"][0][3] for x in r["nodes"][1:]]
    assert roles == ["envelope", "own", "own"] and disjoint(owned(r))


def test_disjoint_siblings_stay_ok():
    src = b"Art 1 one. Art 2 two."
    r = rt(doc_of([nd("A", "Art 1 one.", dict(start=0, end=10)),
                   nd("B", "Art 2 two.", dict(start=11, end=21), num="2")], src), src)
    assert owned(r) == [(0, 10), (11, 21)] and r["tree"]["counters"]["eligible"]
    assert not any(w == "own_overlap" for _, w in r["faults"])


def test_adjacent_siblings_touching_stay_ok():
    src = b"Art 1 one.Art 2 two."
    r = rt(doc_of([nd("A", "Art 1 one.", dict(start=0, end=10)),
                   nd("B", "Art 2 two.", dict(start=10, end=20), num="2")], src), src)
    assert owned(r) == [(0, 10), (10, 20)]


def test_child_starting_inside_parent_and_running_past_it():
    # ie/swmpa2024 s17/2/b with child s17/t1; ie/vatca_rev sch2/p8/2~2 with child sch2/p8/t1:
    # the child begins inside its parent and ends after it; the ancestor holds part of
    # the child words, so it is an envelope and the child keeps its own claim.
    src = b"Art 1 one two. Table three."
    r = rt(doc_of([nd("A", "Art 1 one two.", dict(start=0, end=14)),
                   nd("A/t1", "two. Table three.", dict(start=10, end=27), parent="A", kind="table")], src), src)
    roles = [x["segments"][0][3] for x in r["nodes"][1:]]
    assert roles == ["envelope", "own"] and owned(r) == [(10, 27)]
    assert not any(w == "own_overlap" for _, w in r["faults"])


def test_partial_overlap_with_grandparent_is_envelope():
    src = b"Art 1 (1) one two. Table three."
    r = rt(doc_of([nd("A", "Art 1 (1) one two.", dict(start=0, end=18)),
                   nd("A/1", "(1)", dict(start=6, end=9), parent="A", kind="subsection"),
                   nd("A/1/t1", "two. Table three.", dict(start=14, end=31), parent="A/1", kind="table")], src), src)
    roles = [x["segments"][0][3] for x in r["nodes"][1:]]
    assert roles == ["envelope", "own", "own"] and disjoint(owned(r))
    assert not any(w == "own_overlap" for _, w in r["faults"])


def test_partial_overlap_with_sibling_of_parent_stays_faulted():
    src = b"Art 1 one two. Art 2 x Table three."
    r = rt(doc_of([nd("A", "Art 1 one two.", dict(start=0, end=14)),
                   nd("B", "Art 2 x", dict(start=15, end=22), num="2"),
                   nd("B/t1", "two. Art 2 x Table three.", dict(start=10, end=35), parent="B", kind="table")], src), src)
    assert sum(w == "own_overlap" for _, w in r["faults"]) >= 2
