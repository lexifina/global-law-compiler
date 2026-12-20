import re

import pytest

from compiler.frontends.common.cited_as import ECLI, KINDS, cited_as, standard

NEUTRAL = re.compile(r"^\[(?:19|20)\d\d\]\s+[A-Z]{2,6}\s+\d+\b")
REPORTER = re.compile(r"^\[?(?:19|20)\d\d\]?\s+\d*\s*(?:AC|WLR|All ER|SCR)\s+\d+\b")
DOCKET = re.compile(r"\b(?:No|Nos)\.\s*\d", re.I)
STD = standard(NEUTRAL, REPORTER)


@pytest.mark.parametrize("raw,want", [
    ("ECLI:NL:HR:2020:1", "ecli"), ("  ecli:EU:C:2019:1 ", "ecli"),
    ("[2019] UKSC 5", "neutral"), ("[2019] 1 WLR 22", "reporter"),
    ("Case 123/19", "docket"), ("Smith v Jones", "name_only"), (None, "name_only"), ("", "name_only"),
])
def test_standard_order(raw, want):
    assert cited_as(raw, STD) == want


def test_docket_pattern_and_fallback():
    assert cited_as("Appeal 12 of 2020", STD, docket=DOCKET) == "name_only"
    assert cited_as("Civil Appeal No. 12", STD, docket=DOCKET) == "docket"
    assert cited_as("Smith v Jones", STD, fallback=None) == "docket"


def test_order_is_the_callers():
    both = re.compile(r"^\[2019\]")
    a = cited_as("[2019] UKSC 5", (("ecli", None), ("neutral", both), ("reporter", both)))
    b = cited_as("[2019] UKSC 5", (("ecli", None), ("reporter", both), ("neutral", both)))
    assert (a, b) == ("neutral", "reporter")


def test_interleaved_like_p6():
    special = re.compile(r"^AIR\s")
    tests = (("ecli", ECLI), ("reporter", special), ("neutral", NEUTRAL), ("reporter", REPORTER))
    assert cited_as("AIR 1990 SC 1", tests, fallback=None) == "reporter"
    assert cited_as("[2019] UKSC 5", tests, fallback=None) == "neutral"


def test_object_matcher_and_errors():
    class M:
        def match(self, t):
            return t.endswith("!")
    assert cited_as("x!", (("reporter", M()),)) == "reporter"
    with pytest.raises(ValueError):
        cited_as("x", (("docket", NEUTRAL),))
    with pytest.raises(ValueError):
        cited_as("x", STD, fallback="other")
    assert set(KINDS) == {"ecli", "neutral", "reporter", "docket", "name_only"}
