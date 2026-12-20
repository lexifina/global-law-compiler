"""India family: hyphenated section suffixes (FLAG-20206, FLAG-40167). Synthetic shapes."""
from compiler.frontends.courts.families import family, jx


def legs(t):
    return [c["raw"] for c in jx.extract(t, family("in-sc"))["citations"] if c["type"] == "leg"]


def test_hyphen_capital_suffix_read_whole():
    assert legs("under Section 43-A of the Act.") == ["Section 43-A of the Act"]
    assert legs("see Article 31-A of the Constitution.") == ["Article 31-A of the Constitution"]
    assert legs("charged under Section 120-B(1) IPC") == ["Section 120-B(1)"]


def test_suffix_inside_lists():
    assert legs("Sections 302, 120-B and 34 of the Indian Penal Code") == \
        ["Sections 302, 120-B and 34 of the Indian Penal Code"]


def test_devanagari_suffix():
    assert legs("अनुच्छेद Article २१-क of the Constitution") == ["Article २१-क of the Constitution"]


def test_ranges_and_words_not_consumed():
    assert legs("Sections 12-15 apply") == ["Sections 12"]
    assert legs("Section 5-Appeal lies") == ["Section 5"]
    assert legs("Section 43-A.") == ["Section 43-A"]


def test_compact_and_spaced_subsections_kept():
    assert legs("Section 43A(2) and Section 7 (1)(a)") == ["Section 43A(2) and Section 7 (1)(a)"]
