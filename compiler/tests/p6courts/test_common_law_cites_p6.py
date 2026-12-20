"""FLAG-30131: neutral and common-law reporter citations are labelled as such, civil-law dockets stay dockets."""
import pytest

from compiler.frontends.p6courts import cites

COMMON = [
    ("410 U.S. 113", "reporter"), ("[2019] UKSC 41", "neutral"), ("[2003] EWCA Civ 1406", "neutral"),
    ("2019 SCC 65", "neutral"), ("(1992) 175 CLR 1", "reporter"), ("[1972] HCA 11", "neutral"),
    ("AIR 1973 SC 1461", "reporter"), ("[2005] ZACC 1", "neutral"), ("1999 (3) SA 1 (CC)", "reporter"),
    ("[1964] 6 S.C.R. 238", "reporter"), ("(2004) 3 SCC 214", "reporter"), ("2024 INSC 645", "neutral"),
    ("2023:DHC:1234", "neutral"), ("[2007] SGCA 36", "neutral"), ("[2008] 2 SLR(R) 491", "reporter"),
    ("(1987) 2 NWLR (Pt. 54) 20", "reporter"), ("[1932] AC 562", "reporter"),
    ("A.I.R. 1953 S.C. 478", "reporter"), ("A. I. R. 1975 S. C. 946", "reporter"),
]

CIVIL = [
    ("ECLI:NL:HR:2019:1234", "ecli"), ("BVerwGE 104, 220", "reporter"), ("Bull. 2001, I, n° 12", "reporter"),
    ("FED 2001/12", "reporter"), ("Fed. 2001/12", "docket"), ("I SA/Wr 183/08", "docket"),
    ("II FSK 1234/10", "docket"), ("SA 1234/00", "docket"), ("6 C 3.96", "docket"), ("12-34.567", "docket"),
    ("SA 12.5", "docket"), ("2019 FC 3/2", "docket"),
]


@pytest.mark.parametrize("span,form", COMMON)
def test_common_law_forms(span, form):
    assert cites.cited_as(span) == form


@pytest.mark.parametrize("span,form", CIVIL)
def test_civil_forms_unchanged(span, form):
    assert cites.cited_as(span) == form
