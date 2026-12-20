"""Frozen-tree fixtures of R-HR's courts2 HR triage classes (PROTOCOL-V4 V4.1 rule 6; R-HR, 18 Dec 2026).

Each fixture is one tree as the build stored it (store rows + the source text of its segments), taken from R-HR's
sample-build triage draws at glc b9eb6681 and 591bf18a (seed sha256("R-HR|<commit>|HR"), draws 1-30;
hr-sb9e-NN / hr-s591-NN = draw NN).  POS: the class detector hits the tree.  NEG: a draw the readers read clean;
the R-HR detectors do not hit it.
The trees are frozen, so these test the detectors, not the parser.
Class records: /data/lint/work/ast-wave2/classes/courts2/<id>.json.
"""
import gzip
import json
import os

import pytest

from compiler.tests.classes import detect

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures", "trees")
SUBHEAD = "courts2/HR-subheading-typed-paragraph"
RUNHEAD = "courts2/HR-running-header-typed-paragraph"
MINE = {SUBHEAD, RUNHEAD}
POS = [
    (SUBHEAD, "hr-sb9e-08.json.gz"),
    ("courts2/HR-capstart-continuation", "hr-sb9e-17.json.gz"),
    ("courts2/HR-capstart-continuation", "hr-sb9e-24.json.gz"),
    (RUNHEAD, "hr-s591-02.json.gz"),
    ("courts2/HR-capstart-continuation", "hr-s591-11.json.gz"),
]
NEG = [
    "hr-sb9e-01.json.gz",
    "hr-sb9e-05.json.gz",
    "hr-sb9e-12.json.gz",
    "hr-sb9e-20.json.gz",
    "hr-sb9e-27.json.gz",
    "hr-s591-09.json.gz",
    "hr-s591-16.json.gz",
    "hr-s591-21.json.gz",
    "hr-s591-26.json.gz",
    "hr-s591-29.json.gz",
]


def _hits(name, only):
    with gzip.open(os.path.join(HERE, name), "rt", encoding="utf-8") as f:
        d = json.load(f)
    texts = {k: v.encode("utf-8") for k, v in d["texts"].items()}
    _, hits = detect.detect_tree("courts2", d["rows"], texts.get, unit=d["unit"], only=set(only))
    return hits


@pytest.mark.parametrize("cid,name", POS, ids=["%s:%s" % (c.split("/")[1], n.split(".")[0]) for c, n in POS])
def test_rhr_positive(cid, name):
    assert _hits(name, {cid}), "%s misses %s" % (cid, name)


def test_rhr_subheading_both_instances():
    assert len(_hits("hr-sb9e-08.json.gz", {SUBHEAD})) == 2


def test_rhr_running_header_both_instances():
    assert len(_hits("hr-s591-02.json.gz", {RUNHEAD})) == 2


@pytest.mark.parametrize("name", NEG, ids=[n.split(".")[0] for n in NEG])
def test_rhr_negative(name):
    assert not _hits(name, MINE), "R-HR detector hits clean %s" % name
