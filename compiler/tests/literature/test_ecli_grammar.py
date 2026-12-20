"""ECLI syntax against the published standard and the national court codes.

Literature:
- European e-Justice Portal, "European Case Law Identifier (ECLI)" (last update 17/11/2021),
  https://e-justice.europa.eu/topics/legislation-and-case-law/european-case-law-identifier-ecli_en:
  five elements separated by colons; the ordinal is "up to 25 alphanumeric characters ...
  Dots are allowed, but not other punctuation marks".
- European e-Justice Portal, "ECLI - Germany" (last update 08/12/2021), .../european-case-law-identifier-ecli/de_en:
  court codes BVerfG, BGH, BVerwG, BFH, BAG, BSG (mixed case); BGH ordinal ddmmyy + type letter
  (U/B/V/S) + file reference + "." + digit, e.g. ECLI:DE:BGH:2023:270923BVIIZR113.22.0.
- Council conclusions inviting the introduction of the ECLI, OJ C 127, 29.4.2011, p. 1 (CELEX 52011XG0429(01)).

Measured (EXP-30227): on decisions.csv official_identifier (53 courts with ECLI rows, 516,212 values)
the courts adapter's pattern (glc-f-courts 8c96b17 adapter.py l.466, glc-p6-courts cec48eb l.443)
accepts 477,491; it rejects all 28,675 de-bverwg and 10,005 de-bverfg values. The grammar below
accepts 516,171. FLAG-30128 (risk).
"""
import inspect
import re

import pytest

# country: two upper-case letters (or EU); court code: a letter then up to 6 letters or digits
# (case kept as published); year: four digits; ordinal: up to 25 letters, digits or dots
ECLI = re.compile(r"ECLI:(?:[A-Z]{2}|EU):[A-Za-z][A-Za-z0-9]{0,6}:\d{4}:[A-Za-z0-9.]{1,25}")

# adapter pattern as read at glc-f-courts 8c96b17 (and glc-p6-courts cec48eb), used when the adapter is not importable
ADAPTER_SNAPSHOT = r"ECLI:[A-Z]{2}:[A-Z0-9.]{1,7}:\d{4}:[A-Za-z0-9.]{1,25}"

VALID = [
    "ECLI:DE:BGH:2023:270923BVIIZR113.22.0",
    "ECLI:DE:BVerwG:2016:101116B2WDB3.16.0",
    "ECLI:DE:BVerfG:1998:rs19980114.1bvr186193",
    "ECLI:DE:BSG:2019:1234567",
    "ECLI:NL:HR:2020:1234",
    "ECLI:EU:C:2014:2317",
    "ECLI:CZ:US:2019:1.US.1234.19.1",
]
INVALID = [
    "ECLI:DE:B.H:2023:1",              # dot in the court code
    "ECLI:NL:HR:2020:12-34",           # hyphen in the ordinal
    "ECLI:NL:HR:20:1234",              # two-digit year
    "ECLI:NL:HR:2020:" + "1" * 26,     # ordinal over 25 characters
    "ECLI:NL:HRXXXXXX:2020:1",         # court code over 7 characters
    "ECLI:nl:HR:2020:1",               # country code lower case
    "ECLI:PT: STJ:2018:22.08.3JALRA",  # space inside: printed form, not the identifier
]


@pytest.mark.parametrize("v", VALID)
def test_literature_valid(v):
    assert ECLI.fullmatch(v)


@pytest.mark.parametrize("v", INVALID)
def test_literature_invalid(v):
    assert not ECLI.fullmatch(v)


def _adapter_patterns():
    try:
        from compiler.frontends.courts import adapter
    except Exception:
        return [ADAPTER_SNAPSHOT]
    src = inspect.getsource(adapter)
    found = re.findall(r"re\.fullmatch\(r\"(ECLI:[^\"]+)\"", src)
    return found or [ADAPTER_SNAPSHOT]


@pytest.mark.xfail(strict=True, reason="FLAG-30128: upper-case court code rejects BVerwG/BVerfG")
@pytest.mark.parametrize("v", ["ECLI:DE:BVerwG:2016:101116B2WDB3.16.0", "ECLI:DE:BVerfG:1998:rs19980114.1bvr186193"])
def test_adapter_accepts_mixed_case_court(v):
    assert all(re.fullmatch(p, v) for p in _adapter_patterns())


@pytest.mark.xfail(strict=True, reason="FLAG-30128: dot allowed in the court code")
def test_adapter_rejects_dot_in_court_code():
    assert not any(re.fullmatch(p, "ECLI:DE:B.H:2023:1") for p in _adapter_patterns())


def test_adapter_keeps_upper_case_courts():
    # control: the 51 courts with upper-case codes must stay accepted after any fix
    for v in ("ECLI:DE:BGH:2023:270923BVIIZR113.22.0", "ECLI:NL:HR:2020:1234", "ECLI:CZ:US:2019:1.US.1234.19.1"):
        assert all(re.fullmatch(p, v) for p in _adapter_patterns())


def own_ecli(ecli, decision_date):
    """The decision's own ECLI (DE ordinal form): same year and ddmmyy as its date."""
    p = ecli.split(":")
    y, m, d = decision_date.split("-")
    return len(p) == 5 and p[3] == y and p[4].startswith(d + m + y[2:])


def test_own_ecli_is_not_a_citation():
    assert own_ecli("ECLI:DE:BGH:2023:270923BVIIZR113.22.0", "2023-09-27")
    assert not own_ecli("ECLI:DE:BGH:2021:270921BVIIZR113.20.0", "2023-09-27")
