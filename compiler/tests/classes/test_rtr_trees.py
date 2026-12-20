"""Frozen-tree fixtures of R-TR courts2 TR triage classes (PROTOCOL-V4 V4.1 rule 6; R-TR, 18 Dec 2026).

Trees as the build stored them (store rows + the source text of their segments), from R-TR independent sample draws
(seed sha256("R-TR|<commit>|TR")) at glc 476fe95d (tr-r476-NN) and e34ff1f3 (tr-re34-NN), NN = draw rank.
POS: the class detector hits the tree (reader-confirmed serious).  NEG: read clean; no R-TR detector hits it.
The trees are frozen, so these test the detectors, not the parser.  Records: ast-wave2/classes/courts2/<id>.json.
"""
import gzip
import json
import os

import pytest

from compiler.tests.classes import detect

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures", "trees")
POS = [
    ("courts2/TR-party-role-line-not-party", "tr-re34-06.json.gz"),
    ("courts2/TR-party-role-line-not-party", "tr-re34-14.json.gz"),
    ("courts2/TR-party-role-line-not-party", "tr-re34-30.json.gz"),
    ("courts2/TR-party-role-line-not-party", "tr-r7d1-02.json.gz"),
    ("courts2/TR-party-role-line-not-party", "tr-r7d1-05.json.gz"),
    ("courts2/TR-party-role-line-not-party", "tr-r7d1-15.json.gz"),
    ("courts2/TR-party-role-line-not-party", "tr-r7d1-22.json.gz"),
    ("courts2/TR-party-role-line-not-party", "tr-r5dd-02.json.gz"),
    ("courts2/TR-counsel-line-overjoins-party", "tr-r5dd-05.json.gz"),
    ("courts2/TR-numbered-party-list-item-own-node", "tr-r7d1-02.json.gz"),
    ("courts2/TR-numbered-party-list-item-own-node", "tr-r7d1-22.json.gz"),
    ("courts2/TR-numbered-party-list-item-own-node", "tr-r476-12.json.gz"),
    ("courts2/TR-numbered-party-list-item-own-node", "tr-re34-11.json.gz"),
    ("courts2/TR-quote-cuts-framing-sentence", "tr-r476-30.json.gz"),
    ("courts2/TR-quote-cuts-framing-sentence", "tr-re34-15.json.gz"),
    ("courts2/TR-subheading-typed-paragraph", "tr-r476-26.json.gz"),
    ("courts2/TR-subheading-typed-paragraph", "tr-re34-16.json.gz"),
]
RTR = sorted({c for c, _ in POS})
NEG = ["tr-r476-03.json.gz", "tr-r476-06.json.gz", "tr-r476-13.json.gz", "tr-r476-24.json.gz",
       "tr-re34-01.json.gz", "tr-re34-04.json.gz", "tr-re34-09.json.gz", "tr-re34-13.json.gz",
       "tr-re34-20.json.gz", "tr-re34-23.json.gz", "tr-re34-26.json.gz", "tr-re34-29.json.gz",
       "tr-r7d1-01.json.gz", "tr-r7d1-07.json.gz", "tr-r7d1-11.json.gz", "tr-r7d1-18.json.gz", "tr-r7d1-24.json.gz",
       "tr-r7d1-26.json.gz",
       "tr-r5dd-01.json.gz", "tr-r5dd-13.json.gz", "tr-r5dd-21.json.gz", "tr-r5dd-26.json.gz"]


def _hits(name, only):
    with gzip.open(os.path.join(HERE, name), "rt", encoding="utf-8") as f:
        d = json.load(f)
    texts = {k: v.encode("utf-8") for k, v in d["texts"].items()}
    _, hits = detect.detect_tree("courts2", d["rows"], texts.get, unit=d["unit"], only=set(only))
    return hits


@pytest.mark.parametrize("cid,name", POS, ids=["%s:%s" % (c.split("/")[1], n.split(".")[0]) for c, n in POS])
def test_rtr_positive(cid, name):
    assert _hits(name, {cid}), "%s misses %s" % (cid, name)


@pytest.mark.parametrize("name", NEG, ids=[n.split(".")[0] for n in NEG])
def test_rtr_negative(name):
    hits = _hits(name, RTR)
    assert not hits, [(h[0], h[3][:80]) for h in hits]


def test_rtr_registered():
    for cid in RTR:
        assert cid in detect.REG and detect.REG[cid]["family"] == "courts2", cid
