"""FLAG-40182/40183: an ordinal before a Latin multiplier ("1er bis", "1er BIS", "1erBis")
gives the same key as "1erbis"; a Swiss heading followed by "/", a lowercase letter or a digit
gives no label rather than a shorter prefix. The printed form stays in label_raw / label."""
import pytest

from compiler.frontends.multilang import ch_labels, labels


@pytest.mark.parametrize("raw,key", [
    ("1er bis", "1bis"), ("1er BIS", "1bis"), ("1erBis", "1bis"), ("1erbis", "1bis"),
    ("1er ter", "1ter"), ("2e quater", "2quater"), ("1re Septies", "1septies"),
    # controls, unchanged
    ("1er", "1"), ("4e", "4"), ("25 bis", "25bis"), ("12a", "12a"), ("3septies", "3septies"),
])
def test_norm_label_ordinal_suffix(raw, key):
    assert labels.norm_label(raw) == key


@pytest.mark.parametrize("lang,word", [("fr", "Art."), ("nl", "Art.")])
@pytest.mark.parametrize("printed", ["1er bis", "1er BIS", "1erBis", "1erbis"])
def test_heading_keys(lang, word, printed):
    rows = labels.segment(f"{word} {printed}. X.\n{word} 2. Y.", lang)
    assert [r["key"] for r in rows] == ["1bis", "2"]


@pytest.mark.parametrize("line,lab", [
    ("# Art. 1er bis Titel", "Art. 1er bis"),
    ("# Art. 3 Quater Titel", "Art. 3 Quater"),
    ("# Art. 4 septies", "Art. 4 septies"),
    ("# Art. 1er/2", None),
    ("# Art. 1er bis/2", None),
    ("# Art. 3x", "Art. 3x"),
    # controls
    ("# Art. 5 bis 7", "Art. 5 bis 7"),
    ("# Art. 25 bis", "Art. 25 bis"),
    ("# Art. 12a Titel", "Art. 12a"),
    ("# Art. 25bisRéserve", "Art. 25bis"),
])
def test_ch_head_label(line, lab):
    assert ch_labels.head_label(line) == lab


def test_ch_upper_suffix_same_key():
    assert ch_labels.norm(ch_labels.head_label("# Art. 3 Quater Titel")) == \
        ch_labels.norm(ch_labels.head_label("# Art. 3quater Titel"))
