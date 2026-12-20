"""The shared cited_as gives the same answer as each frontend's own copy, on its own patterns."""
import importlib
import os
import sys

import pytest

from compiler.frontends.common.cited_as import ECLI, cited_as, standard

SAMPLES = ["ECLI:NL:HR:2020:1", "ecli:EU:C:2019:1", "[2019] UKSC 5", "[2019] 1 WLR 22", "2019 SCC OnLine Del 12",
           "AIR 1990 SC 1", "(2001) 3 SCC 44", "Civil Appeal No. 12 of 2020", "Case 123/19", "Smith v Jones",
           "2020:HR:123", "Cass. civ. 1re, 5 mars 2020, n° 19-10.123", "BGE 140 III 86", "", "  "]


FRONT = os.path.join(os.path.dirname(__file__), "..", "..", "frontends")


def _mod(name):
    """Package import first (relative imports), then top level (frontends that import siblings)."""
    errs = []
    for full in ("compiler.frontends." + name, name):
        if full == name:
            if FRONT not in sys.path:
                sys.path.insert(0, FRONT)
            top = name.split(".")[0]
            if getattr(sys.modules.get(top), "__file__", None) is None:
                sys.modules.pop(top, None)  # a namespace stub left by the failed package import
        try:
            return importlib.import_module(full)
        except Exception as e:  # the frontend is not importable this way
            errs.append("%s: %s" % (full, e))
    pytest.skip("; ".join(errs))


def test_courts_adapter():
    m = _mod("courts.adapter")
    for s in SAMPLES:
        assert cited_as(s, standard(m.NEUTRAL, m.REPORTER)) == m.cited_as(s), s


def test_courts_repo_extra():
    m = _mod("courts_repo.extra")
    for s in SAMPLES:
        assert cited_as(s, standard(m.NEUTRAL, m.REPORTER), docket=m.DOCKET) == m.cited_as(s), s


def test_p6courts_cites():
    m = _mod("p6courts.cites")
    tests = (("ecli", ECLI), ("reporter", m._REPORTER), ("neutral", m.NEUTRAL), ("reporter", m.COMMON_REPORTER))
    for s in SAMPLES:
        assert cited_as(s, tests, fallback=None) == m.cited_as(s), s
