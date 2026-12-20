"""Literature test: multi-target citations (AKN 1.0 mref/rref).

Akoma Ntoso 1.0 (OASIS Standard, akomantoso30.xsd lines 4427 and 4437):
mref is "an inline element containing multiple references (each in turn
represented by a ref element)"; rref is "a range of references between the
IRI specified in the from attribute and the one specified in the upTo
attribute".  So one citation span may carry several members, each a single
target or a from/upTo range.  EXP-30220 measured 7.1% of 2.79M citation
spans (ee, nl, de, at, cz) as enumerations.  Report table 7 holds one
target_path plus range_end per span (FLAG-30124).

Self-contained: literal fixtures, no branch import.
"""
import re

import pytest

_NUM = r"\d+[a-z]?(?:[\u00b9\u00b2\u00b3\u2070-\u2079]+)?"
_RANGE = re.compile(r"^\s*(?:[\u2013\u2014-]|tot en met|t/m|bis|až|kuni)\s*$")
_ENUM = re.compile(r"^\s*(?:,|ja|en|und|oder|a|i|nebo|sowie|of|või)\s*$")
_YEAR = re.compile(r"^(1[89]|20)\d\d$")


def members(span):
    """Split a citation span into AKN-like members: ('ref', x) or ('rref', a, b)."""
    toks = [(m.group(0), m.start(), m.end()) for m in re.finditer(_NUM, span)]
    toks = [t for t in toks if not _YEAR.match(t[0])]
    out, i = [], 0
    while i < len(toks):
        if i + 1 < len(toks) and _RANGE.match(span[toks[i][2]:toks[i + 1][1]]):
            out.append(("rref", toks[i][0], toks[i + 1][0]))
            i += 2
        else:
            out.append(("ref", toks[i][0]))
            i += 1
        if i < len(toks) and out and not _ENUM.match(span[toks[i - 1][2]:toks[i][1]]):
            break
    return out


CASES = [
    ("§§ 1, 2 und 7", [("ref", "1"), ("ref", "2"), ("ref", "7")]),
    ("artikelen 2, 4, 5, 7, 9, 10, 12-19, 23 en 25",
     [("ref", "2"), ("ref", "4"), ("ref", "5"), ("ref", "7"), ("ref", "9"),
      ("ref", "10"), ("rref", "12", "19"), ("ref", "23"), ("ref", "25")]),
    ("§ 30 odst. 2, 4, 5 a 6",
     [("ref", "30")]),  # odst. starts a deeper level; members follow below
    ("Paragrahvides 49–52 ja 54¹ ja 54⁵",
     [("rref", "49", "52"), ("ref", "54¹"), ("ref", "54⁵")]),
    ("§§ 3 bis 5 und 8 bis 10", [("rref", "3", "5"), ("rref", "8", "10")]),
]


def mref_model(ms):
    """AKN shape: an mref of ref/rref children; every member kept."""
    return {"mref": [{"href": m[1]} if m[0] == "ref" else {"from": m[1], "upTo": m[2]}
                     for m in ms]}


def table7_row(ms):
    """Report table 7 shape: one target_path and one range_end per span."""
    first = ms[0]
    return {"target_path": first[1], "range_end": first[2] if first[0] == "rref" else None}


def expand_mref(model):
    return [("ref", c["href"]) if "href" in c else ("rref", c["from"], c["upTo"])
            for c in model["mref"]]


def expand_table7(row):
    if row["range_end"]:
        return [("rref", row["target_path"], row["range_end"])]
    return [("ref", row["target_path"])]


@pytest.mark.parametrize("span,expected", CASES)
def test_member_split(span, expected):
    assert members(span) == expected


def test_odst_members():
    assert members("odst. 2, 4, 5 a 6") == [("ref", "2"), ("ref", "4"), ("ref", "5"), ("ref", "6")]


def test_year_not_member():
    assert members("§ 5 des Gesetzes von 1990") == [("ref", "5")]


@pytest.mark.parametrize("span,expected", CASES)
def test_mref_holds_every_member(span, expected):
    assert expand_mref(mref_model(members(span))) == expected


@pytest.mark.xfail(reason="FLAG-30124: table 7 holds one target_path + range_end per span",
                   strict=True)
def test_table7_single_row():
    lost = 0
    for span, expected in CASES:
        lost += len(expected) - len(expand_table7(table7_row(members(span))))
    assert lost == 0
