"""India family: a wrapped act name (FLAG-20219). One line break inside the act name is kept; a blank line ends the citation."""
from compiler.frontends.courts.families import family, jx


def legs(t):
    return [c["raw"] for c in jx.extract(t, family("in-sc"))["citations"] if c["type"] == "leg"]


def test_blank_line_ends_citation():
    got = legs("under Section 302 of the Indian H\n\nA Penal Code was")
    assert got and got[0].startswith("Section 302")
    assert "\n\n" not in got[0]


def test_single_wrap_kept():
    got = legs("under Section 302 of the Indian\nPenal Code, 1860 was")
    assert got and got[0].startswith("Section 302 of the Indian")
    assert "Penal Code" in got[0]


def test_same_line_kept():
    got = legs("under Section 302 of the Indian Penal Code, 1860 was")
    assert got and got[0].startswith("Section 302 of the Indian Penal Code")
