"""Label tests on held cases from the Estonian corpus (paths cited) and on
planted strings (marked synthetic)."""
import pytest
from conftest import CORPUS
from ee_git import labels as L


def first(path):
    with open(CORPUS / path, encoding="utf-8") as f:
        return f.readline()


@pytest.mark.parametrize("path,key,printed", [
    ("seadused/avrs/para-039.md", "38_1", "\u00a7 38\u00b9"),   # file name says 39
    ("seadused/es/para-038.md", "37_2", "\u00a7 37\u00b2"),      # file name says 38
    ("seadused/rkvs/para-005b1.md", "5_1", "\u00a7 5\u00b9"),
    ("seadused/kmsk/para-047.md", "42..47", "\u00a7 42. \u2013 \u00a7 47"),
    ("seadused/oras/para-20-24.md", "20..24", "\u00a7 20\u201324"),
    ("seadused/ovtos/para-5-7.md", "5..7", "\u00a7 5 - 7"),
    ("seadused/es/preambul.md", "pre", "Preambul"),
])
def test_held_headings(path, key, printed):
    h = L.parse_heading(first(path))
    assert h["key"] == key
    assert h["label"] == printed


def test_held_unreadable_heading_is_unknown():
    # evks para-057.md holds "# ." only (4 bytes): no label, never guessed
    h = L.parse_heading(first("seadused/evks/para-057.md"))
    assert h["key"] is None and h["form"] == "unknown"
    assert L.label(first("seadused/evks/para-057.md"), None, use_path=False) == (None, "unknown")
    assert L.label(first("seadused/evks/para-057.md"), "para-057.md", use_path=True) == ("57", "path")


def test_heading_wins_over_path():
    # avrs para-039.md is \u00a7 38\u00b9: the path would say 39
    assert L.label(first("seadused/avrs/para-039.md"), "para-039.md", True) == ("38_1", "heading")
    assert L.parse_filename("para-039.md") == "39"


@pytest.mark.parametrize("name,key", [
    ("para-001.md", "1"), ("para-048b2.md", "48_2"), ("para-20-24.md", "20..24"),
    ("preambul.md", "pre"), ("README.md", None), ("sisukord.md", None)])
def test_filenames(name, key):
    assert L.parse_filename(name) == key


@pytest.mark.parametrize("raw,key", [   # synthetic strings
    ("54\u00b2", "54_2"), ("\u00a7 54\u00b2", "54_2"), ("\u00a7 007", "7"),
    ("\u00a7 12\u00b9\u2070", "12_10"), ("\u00a7 42. \u2013 \u00a7 47", "42..47"),
    ("20\u201324", "20..24"), ("Preambul", "pre"), ("", None), ("\u00a7 a", None)])
def test_canon_planted(raw, key):
    assert L.canon(raw) == key


def test_title_kept_exact():
    h = L.parse_heading("# \u00a7 1. Reguleerimisala\n")
    assert h == {"label": "\u00a7 1", "key": "1", "title": "Reguleerimisala", "form": "single"}


def test_nfc():
    # decomposed input is normalised before reading
    h = L.parse_heading("# \u00a7 2. Su\u0308ndmus")
    assert h["title"] == "S\u00fcndmus"


def test_exact_label_slice_no_space():
    """FLAG-10106: the printed label is the exact input slice; the key stays separate."""
    h = L.parse_heading("# \u00a754\u00b2. Test")
    assert h["label"] == "\u00a754\u00b2"
    assert h["key"] == "54_2"
    h = L.parse_heading("# \u00a7 54\u00b2. Test")
    assert h["label"] == "\u00a7 54\u00b2"


# FLAG-10110 and FLAG-7: a range keeps its title and its superscript; a
# number followed by anything that is not ". title" is unknown, never the
# bare number. Synthetic inputs (planted), kept apart from held cases.
@pytest.mark.parametrize("line,key,label,title", [
    ("# \u00a7 7 \u2013 \u00a7 9\u00b9.", "7..9_1", "\u00a7 7 \u2013 \u00a7 9\u00b9", ""),
    ("# \u00a7 7 \u2013 \u00a7 9\u00b9. Range", "7..9_1", "\u00a7 7 \u2013 \u00a7 9\u00b9", "Range"),
    ("# \u00a7 7\u00b2\u2013 9. Title", "7_2..9", "\u00a7 7\u00b2\u2013 9", "Title"),
    ("# \u00a7 7", "7", "\u00a7 7", ""),
])
def test_planted_range_and_bare(line, key, label, title):
    h = L.parse_heading(line)
    assert (h["key"], h["label"], h["title"]) == (key, label, title)


@pytest.mark.parametrize("line", [
    "# \u00a7 7a. Title", "# \u00a7 7\u00b9a. Title", "# \u00a7 7 9", "# \u00a7 7 Title",
    "# \u00a7 7. \u2013 \u00a7 9 Title", "# \u00a7 7\u00b9b",
])
def test_planted_invalid_suffix_is_unknown(line):
    h = L.parse_heading(line)
    assert h["key"] is None and h["form"] == "unknown"
    assert h["label"] == line.lstrip("#").strip()   # heading text kept
    assert L.label(line, None, use_path=False) == (None, "unknown")
