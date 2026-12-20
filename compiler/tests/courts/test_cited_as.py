"""FLAG-30126: reference.cited_as of decision citations follows the common-law grammar of
compiler/tests/literature/test_reporter_cites.py and keeps the civil-law labels."""
import pytest
from compiler.frontends.courts import adapter as A

CANON = [
    ("410 U.S. 113", "reporter"), ("[2019] UKSC 41", "neutral"), ("[2003] EWCA Civ 1406", "neutral"),
    ("2019 SCC 65", "neutral"), ("(1992) 175 CLR 1", "reporter"), ("[1972] HCA 11", "neutral"),
    ("AIR 1973 SC 1461", "reporter"), ("[2005] ZACC 1", "neutral"), ("1999 (3) SA 1 (CC)", "reporter"),
    ("[1964] 6 S.C.R. 238", "reporter"), ("(2004) 3 SCC 214", "reporter"), ("2024 INSC 645", "neutral"),
    ("2023:DHC:1234", "neutral"), ("[2007] SGCA 36", "neutral"), ("[2008] 2 SLR(R) 491", "reporter"),
    ("(1987) 2 NWLR (Pt. 54) 20", "reporter"), ("[1932] AC 562", "reporter"),
    ("2021 SCC OnLine SC 123", "reporter"), ("(2202) 4 SCC 566", "reporter"),
    ("ECLI:NL:HR:2019:1234", "ecli"), ("ECLI:CH:BGER:2014:4A.123.2014", "ecli"),
    ("Civil Appeal No. 1483 of 1968", "docket"), ("Criminal Appeal Nos. 12-14 of 2001", "docket"),
    ("BGE 140 III 86", "reporter"), ("BVerfGE 7, 198", "reporter"), ("NJW 2019, 1234", "reporter"),
    ("4A_123/2014", "docket"), ("I ZR 12/19", "docket"), ("Lebon", "reporter"), ("arrêt Blanco", "name_only"),
]


@pytest.mark.parametrize("raw,form", CANON)
def test_cited_as(raw, form):
    assert A.cited_as(raw) == form


def test_reporter_match_excludes_neutral():
    assert A.REPORTER.match("(2004) 3 SCC 214") and not A.REPORTER.match("2019 SCC 65")
    assert A.REPORTER.match("BGE 140 III 86") and not A.REPORTER.match("2024 INSC 645")
