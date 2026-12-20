"""FLAG-10200 (b84a2f1, C02_roles 0/646): a provision whose words surround a child note
(a marginal "Regulation 3 amended") must mark its own words lead_in / between / closing,
and the tree must still replay byte for byte."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
for p in (ROOT, os.path.join(ROOT, "compiler", "tests"), HERE):
    sys.path.insert(0, p)
from glcv.checks import Index, c02_roles, c03_replay, replay_tree
from compiler.frontends.pdffam import adapter as A
from pdffam.test_extract import make_pdf
from pdffam.test_adapter import rec, bundle_of

LINES = ["1. Title.", "Words.", "2. Change.", "Regulation 3", "amended", "Text.", "3. Expiry."]


def build(pages):
    d = make_pdf(pages)
    b, _ = bundle_of([(d, rec(d, path="f.pdf", act="acts/f.md"))])
    return Index(b)


def test_role_segments_unit():
    p = A.N("provision", "2.")
    p.lines = [(17, 27), (28, 40), (41, 48), (49, 54)]
    c = A.N("note")
    c.lines = [(28, 40), (41, 48)]
    p.children = [c]
    assert A.role_segments(p, "h") == [["h", 17, 27, "lead_in"], ["h", 49, 54, "closing"]]
    leaf = A.N("provision", "1.")
    leaf.lines = [(0, 9)]
    assert A.role_segments(leaf, "h") is None
    root = A.N("instrument")
    root.lines, root.children = [(0, 5)], [c]
    assert A.role_segments(root, "h") is None


def test_between_role():
    p = A.N("paragraph", "(1)")
    a, b = A.N("point", "(a)"), A.N("point", "(b)")
    a.lines, b.lines = [(10, 20)], [(30, 40)]
    p.lines, p.children = [(0, 9), (21, 29), (41, 50)], [a, b]
    assert [r for *_, r in A.role_segments(p, "h")] == ["lead_in", "between", "closing"]


def test_roles_and_replay_on_pdf():
    ix = build([LINES])
    r2, r3 = c02_roles(ix), c03_replay(ix)
    assert r3["ok"], r3
    assert r2["ok"], r2
    for t in ix.trees.values():
        root = ix.by_key[t["root_key"]]
        got, gaps = replay_tree(ix, root)
        for th, g in got.items():
            assert g == ix.text_bytes(th)
            assert gaps == []
    roles = [r for n in ix.nodes for *_, r in n["segments"] if r]
    assert any(n["kind"] == "note" for n in ix.nodes)   # the marginal note is a child
    assert r2["den"] > 0 and set(roles) <= {"lead_in", "between", "closing"}
