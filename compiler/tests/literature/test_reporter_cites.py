"""Case-citation form (reference.cited_as) against the common-law citation grammar.

Literature:
- Cushman, Dahl, Lissner (2021), "eyecite: A tool for parsing legal citations",
  Journal of Open Source Software 6(66):3617, doi:10.21105/joss.03617; its reporter
  table is Free Law Project reporters-db (github.com/freelawproject/reporters-db).
- Practice Direction (Judgments: Form and Citation) [2001] 1 WLR 194 (England and Wales):
  the neutral citation "[year] COURT number" is independent of any printed reporter;
  the same form is used by the HCA, ZACC, SGCA, UKSC, SCC (Canada), INSC (India).

Measured (EXP-30224): on the in-sc gen2 references, 8,658 of 13,010 case spans (66.55%)
carry a neutral or reporter citation labelled "docket" by the frontend expression,
reproduced at glc-f-courts c60a743; across 10 common-law courts 173,286 neutral or
reporter hits, 0 labelled as such. The schema lists "neutral", no frontend emits it.

The reference classifier below is the literature's form grammar. The frontend checks
are xfail (FLAG-30126, risk) until the frontends adopt one shared common-law grammar.
"""
import re

import pytest

# a printed law report (AC, QB, WLR ...) after "[year]" is a reporter, not a court code
_NEUTRAL = re.compile(
    r"^\[(?:19|20)\d\d\]\s+(?!(?:AC|QB|KB|Ch|WLR|CLR|SCR|SLR|SCC|SA)\b)[A-Z]{2,8}(?:\s+(?:Civ|Crim|Admin|Fam|Ch|QB|KB|Comm|Pat|TCC|IPEC))?\s+\d+\b"
    r"|^(?:19|20)\d\d\s+(?:SCC|INSC|ONCA|BCCA|ABCA|QCCA|FCA|FC|SKCA|NSCA|CSC)\s+\d+\b"
    r"|^(?:19|20)\d\d:[A-Z]{2,8}(?:-[A-Z]+)?:\d+\b")
_ABBR = (r"(?:U\.\s?S\.|S\.\s?Ct\.|L\.\s?Ed\.(?:\s?2d)?|F\.(?:\s?[234]d)?|CLR|S\.\s?C\.\s?R\.|SCR|SCC|SA|"
         r"WLR|AC|QB|KB|Ch|All\s+ER|SLR(?:\(R\))?|NWLR\s+\(Pt\.\s*\d+\))")
_REPORTER = re.compile(
    r"^(?:[\[(](?:18|19|20)\d\d[\])]\s+)?(?:\d+\s+)?" + _ABBR + r"\s+\d+\b"
    r"|^A\.?\s?I\.?\s?R\.?\s+(?:19|20)\d\d\s+[A-Z][A-Za-z]*\.?(?:\s?[A-Z][a-z]*\.)?\s+\d+\b"
    r"|^(?:19|20)\d\d\s+\(\d+\)\s+SA\s+\d+")
_DOCKET = re.compile(r"\b(?:No|Nos)\.\s*\d|\bAppeal\s+No\b", re.I)


def literature_cited_as(span):
    s = span.strip()
    if s.upper().startswith("ECLI:"):
        return "ecli"
    if _NEUTRAL.match(s):
        return "neutral"
    if _REPORTER.match(s):
        return "reporter"
    if _DOCKET.search(s):
        return "docket"
    return "other"


CANON = [
    ("410 U.S. 113", "reporter"),
    ("[2019] UKSC 41", "neutral"),
    ("[2003] EWCA Civ 1406", "neutral"),
    ("2019 SCC 65", "neutral"),
    ("(1992) 175 CLR 1", "reporter"),
    ("[1972] HCA 11", "neutral"),
    ("AIR 1973 SC 1461", "reporter"),
    ("[2005] ZACC 1", "neutral"),
    ("[1999] ZACC 3", "neutral"),
    ("1999 (3) SA 1 (CC)", "reporter"),
    ("[1964] 6 S.C.R. 238", "reporter"),
    ("(2004) 3 SCC 214", "reporter"),
    ("2024 INSC 645", "neutral"),
    ("2023:DHC:1234", "neutral"),
    ("[2007] SGCA 36", "neutral"),
    ("[2008] 2 SLR(R) 491", "reporter"),
    ("(1987) 2 NWLR (Pt. 54) 20", "reporter"),
    ("[1932] AC 562", "reporter"),
    ("ECLI:NL:HR:2019:1234", "ecli"),
    ("Civil Appeal No. 1483 of 1968", "docket"),
]
COMMON_LAW = [(s, f) for s, f in CANON if f in ("neutral", "reporter")]


@pytest.mark.parametrize("span,form", CANON)
def test_literature_grammar(span, form):
    assert literature_cited_as(span) == form


def test_docket_stays_docket():
    for s in ("Civil Appeal No. 1483 of 1968", "Writ Petition (Civil) No. 135 of 1970",
              "Criminal Appeal Nos. 12-14 of 2001"):
        assert literature_cited_as(s) == "docket"


def _adapter_cited_as(raw):
    adapter = pytest.importorskip("compiler.frontends.courts.adapter")
    if hasattr(adapter, "cited_as"):
        # glc-f-courts 02a222ad and later: the adapter exposes its own classifier
        return adapter.cited_as(raw)
    # older bases (no classifier): the reference row labels common-law forms docket
    pytest.xfail("FLAG-30126: adapter has no cited_as on this base")


@pytest.mark.parametrize("span,form", COMMON_LAW)
def test_courts_adapter_common_law(span, form):
    assert _adapter_cited_as(span) == form


# FLAG-30131 reconciled 2026-12-16: fixed in p6courts a88a6235 (glc-p6-courts, in main); regression guard
@pytest.mark.parametrize("span,form", COMMON_LAW)
def test_p6courts_common_law(span, form):
    cites = pytest.importorskip("compiler.frontends.p6courts.cites")
    assert cites.cited_as(span) == form


def test_courts_adapter_keeps_civil_and_docket():
    assert _adapter_cited_as("BGE 140 III 86") == "reporter"
    assert _adapter_cited_as("ECLI:CH:BGER:2014:4A.123.2014") == "ecli"
    assert _adapter_cited_as("Civil Appeal No. 1483 of 1968") == "docket"


# EXP-30229: the All India Reporter is printed dotted and spaced as well ("A.I.R.", "A. I. R.",
# court "S.C." / "S. C."); reporters-db lists such spelling variations per reporter. In the in-sc
# gen2 sample 138 of 20,108 case refs (0.69%) take one of these shapes and are labelled docket by
# the courts adapter at glc-f-courts 5a53d55 (its AIR pattern needs "AIR" and an undotted court).
AIR_VARIANTS = ["A.I.R. 1953 S.C. 478", "A. I. R. 1975 S. C. 946", "AIR 1960 S.C. 1080",
                "AIR. 1954 SC 652", "A.I.R. 1951 SC 41"]


@pytest.mark.parametrize("span", AIR_VARIANTS)
def test_literature_air_variants(span):
    assert literature_cited_as(span) == "reporter"


@pytest.mark.xfail(strict=False, reason="FLAG-30130: dotted or spaced AIR forms labelled docket")
@pytest.mark.parametrize("span", AIR_VARIANTS)
def test_courts_adapter_air_variants(span):
    assert _adapter_cited_as(span) == "reporter"
