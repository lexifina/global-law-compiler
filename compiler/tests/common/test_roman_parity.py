"""Parity of private Roman-numeral checks with common/label_numbers (coach, 16 Dec 19:40Z).

scripts/numerals.roman_ok keeps its own table and canonical-form check. This test pins it
to label_numbers.roman_canonical (plus the documented 1..3999 range) so the two cannot drift,
and pins pdffam/labels.label_number on canonical numerals to label_numbers.roman_value.
"""
from __future__ import annotations

import pytest

from compiler.frontends.common import label_numbers as ln

numerals = pytest.importorskip("compiler.frontends.scripts.numerals")

INVALID = ["", "IIII", "VX", "IC", "MMMM", "abc", "IIV", "VV", "LL", "DD", "XM", "IL",
           "MCMC", "CMM", "XXXX", "iiii", "0", "I I", "Ⅳ"]


def shared_ok(s: str) -> bool:
    v = ln.roman_value(s, ln.ROMAN_FULL)
    return ln.roman_canonical(s) and v is not None and 1 <= v <= 3999


@pytest.mark.parametrize("case", ["upper", "lower"])
def test_all_canonical_accepted(case):
    bad = []
    for n in range(1, 4000):
        s = ln.to_roman(n)
        s = s if case == "upper" else s.lower()
        if not numerals.roman_ok(s) or not shared_ok(s):
            bad.append(s)
    assert bad == []


@pytest.mark.parametrize("s", INVALID)
def test_invalid_agree(s):
    assert numerals.roman_ok(s) == shared_ok(s)
    assert numerals.roman_ok(s) is False


def test_pdffam_label_number_matches_roman_value():
    labels = pytest.importorskip("compiler.frontends.pdffam.labels")
    bad = [n for n in range(1, 4000)
           if labels.label_number(ln.to_roman(n)) != ln.roman_value(ln.to_roman(n), ln.ROMAN_FULL)]
    assert bad == []
