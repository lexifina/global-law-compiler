"""Regression fixtures of the defect classes (PROTOCOL v3 item 4; CLS1, 18 Dec 2026).

Each case is a minimal source excerpt (fixtures/<family>-<class>.<ext>, layout copied from the held sources, text
written for the fixture) built with the family's own emitter, and the expected tree: the class detector of
compiler/tests/classes/detect.py finds nothing, and the stated pieces of text sit in the same node or in
different nodes.  A case whose class is still open on the parser is marked xfail(strict=True): it fails today on
purpose; when the fixer's change lands it passes, strict turns the pass into a failure, and the fixer removes
the mark in the same merge.  Class records: /data/lint/work/ast-wave2/classes/<family>/<class-id>.json.
"""
import os

import pytest

from compiler.tests.classes import builders as B
from compiler.tests.classes import detect

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures")
OPEN = "class open at glc main 248ad47f (CLS1 18 Dec); remove this mark in the merge that fixes it"

CASES = [
    dict(cid="courts2/TR-hard-wrap-split", unit="tr-danistay", build=B.courts2("tr-danistay", "rules_tr"),
         src="courts2-TR-hard-wrap-split.txt", same=[("çalıştay, internet", "ortamında duyuru")]),  # passes on main 9b2c5ec9 (20 Dec): mark removed
    dict(cid="gazette/LV-whole-regulation-one-provision", unit="2:lv-vestnesis-cabinet-originals20",
         build=B.gazette("2:lv-vestnesis-cabinet-originals20", "acts/2014/1.1"),
         src="gazette-LV-whole-regulation-one-provision.md",
         apart=[("1. Noteikumi", "2. Reģistrācijas"), ("2. Reģistrācijas", "3. Ministrija")], open=True),
    dict(cid="gazette/UA-whole-resolution-one-provision", unit="2:ua-courier-single-adoption-gazette-r2",
         build=B.gazette("2:ua-courier-single-adoption-gazette-r2", "acts/regulation/2025/2025-02-11-1"),
         src="gazette-UA-whole-resolution-one-provision.md",
         apart=[("1. Затвердити", "2. Міністерству"), ("2. Міністерству", "3. Ця постанова")]),  # fixed FX3 dd0eea8a: passes at 248ad47f
    dict(cid="gazette/AZ-whole-decree-one-provision", unit="2:az-azerbaycan-gazette-presidential-r2-recovered",
         build=B.gazette("2:az-azerbaycan-gazette-presidential-r2-recovered", "acts/decree/2016/1"),
         src="gazette-AZ-whole-decree-one-provision.md",
         apart=[("1. İdman", "2. Azərbaycan"), ("2. Azərbaycan", "3. Bu Fərman")]),  # fixed FX3 dd0eea8a: passes at 248ad47f
    dict(cid="gazette/FR-letter-spaced-annex", unit="2:fr-jo-r4",
         build=B.gazette("2:fr-jo-r4", "2013/03/arrete-2013-03-05-1"), src="gazette-FR-letter-spaced-annex.md",
         same=[("## Annexe", "A N N E X E"), ("A N N E X E", "2. Délai moyen")], open=True),
    dict(cid="scripts/BA-whole-decision-one-provision", unit="l:ba-banja-luka",
         build=B.scripts("l:ba-banja-luka", "sr-Cyrl/1", "acts/ordinance/2021/1-1", "acts/ordinance/2021/1-1.md"),
         src="scripts-BA-whole-decision-one-provision.md",
         apart=[("## I\n", "## II\n"), ("## II\n", "## III\n")], open=True),
]


def _nodes(rows):
    return [(r["kind"], r["segments"][0][1], r["segments"][0][2], r.get("parent_key")) for r in rows if r.get("segments")]


def _smallest(rows, off, kinds=None):
    best = None
    for kind, a, b, parent in _nodes(rows):
        if parent is None or (kinds and kind not in kinds):
            continue
        if a <= off < b and (best is None or b - a < best[2] - best[1]):
            best = (kind, a, b)
    return best


def _off(data, s):
    i = data.find(s.encode())
    assert i >= 0, "fixture text missing: %r" % s
    return i


def run_case(c):
    data = open(os.path.join(HERE, c["src"]), "rb").read()
    rows = c["build"](data)
    fam = c["cid"].split("/")[0]
    _, hits = detect.detect_tree(fam, rows, lambda sha: data, unit=c["unit"], only={c["cid"]})
    problems = ["%s at %d: %s" % (h[0], h[1], h[3][:80]) for h in hits]
    for a, b in c.get("same", ()):
        oa, ob = _off(data, a), _off(data, b)
        n = _smallest(rows, oa)
        if not (n and n[1] <= ob < n[2]):
            problems.append("%r and %r not in one node (%r)" % (a, b, n))
    for a, b in c.get("apart", ()):
        oa, ob = _off(data, a), _off(data, b)
        n = _smallest(rows, oa, {"provision", "point", "paragraph", "division", "subparagraph"})
        if not n or n[1] <= ob < n[2]:
            problems.append("%r and %r in one node (%r)" % (a, b, n))
    for a, kind in c.get("outside", ()):
        n = _smallest(rows, _off(data, a))
        if n and n[0] == kind:
            problems.append("%r held in a %s node" % (a, kind))
    return problems


@pytest.mark.parametrize("case", [pytest.param(c, id=c["cid"].replace("/", ":"),
                                               marks=[pytest.mark.xfail(strict=True, reason=OPEN)] if c.get("open") else [])
                                  for c in CASES])
def test_class_fixture(case):
    problems = run_case(case)
    assert not problems, problems


def test_detectors_registered():
    """Every fixture names a registered detector; every detector has a family and countries."""
    for c in CASES:
        assert c["cid"] in detect.REG, c["cid"]
    for cid, d in detect.REG.items():
        assert d["family"] and d["countries"] and cid.startswith(d["family"] + "/"), cid
