"""India family: printed dash suffixes and capital-letter components (FLAG-20213). Synthetic shapes."""
from compiler.frontends.courts.families import family, jx


def legs(t):
    return [c["raw"] for c in jx.extract(t, family("in-sc"))["citations"] if c["type"] == "leg"]


def test_printed_dash_suffixes():
    assert legs("See Rule 1\u2011A(2).") == ["Rule 1\u2011A(2)"]
    assert legs("See Section 32\u2013R of the Tenancy Act.") == ["Section 32\u2013R of the Tenancy Act"]
    assert legs("See Rule 1-A(2).") == ["Rule 1-A(2)"]


def test_capital_components():
    assert legs("See Section 13(J)(e) of the Act.") == ["Section 13(J)(e) of the Act"]
    assert legs("See Section 17(1)(A) of the Act.") == ["Section 17(1)(A) of the Act"]


def test_words_and_ranges_not_suffixes():
    assert legs("See Section 13\u2013Additional.") == ["Section 13"]
    assert legs("See Section 13\u2011Appeal.") == ["Section 13"]
    assert legs("See Section 13 (Note).") == ["Section 13"]
    assert legs("See Sections 12\u201315.")[0].startswith("Sections 12")
    assert "15" not in legs("See Sections 12\u201315.")[0]
