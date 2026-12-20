"""FLAG-30126: reporter prefixes are case-exact as printed, so "Fed." is not the Dutch reporter FED."""
from compiler.frontends.p6courts import cites


def test_fed_upper_is_reporter():
    assert cites.cited_as("FED 2001/12") == "reporter"


def test_fed_mixed_case_is_not_reporter():
    assert cites.cited_as("Fed. 2001/12") == "docket"
    assert cites.cited_as("fed 2001/12") == "docket"


def test_bulletin_both_printed_forms():
    assert cites.cited_as("Bull. 1967, III, n° 147") == "reporter"
    assert cites.cited_as("BULL 1954, III, N° 132, P 97") == "reporter"
    assert cites.cited_as("BULL. 1967, III, N° 147") == "reporter"


def test_lower_case_prefix_is_not_reporter():
    assert cites.cited_as("njw 2001, 12") == "docket"
    assert cites.cited_as("NJW 2001, 12") == "reporter"


def test_ecli_and_docket_unchanged():
    assert cites.cited_as("ECLI:NL:HR:2019:123") == "ecli"
    assert cites.cited_as("n° 19-12.345") == "docket"
