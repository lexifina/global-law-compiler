"""BE/CH: a Latin suffix in any case, joined or after one space, is part of the label
(FLAG-40177); a German "bis" followed by a number is a range, not a suffix (FLAG-40178)."""
from compiler.frontends.multilang import ch_labels, labels


def test_suffix_forms():
    for line, raw, key in (("Art. 10BIS. Objet.", "Art. 10BIS", "10bis"),
                           ("Art. 29 sexies. Suite.", "Art. 29 sexies", "29sexies"),
                           ("Artikel 6 quater", "Artikel 6 quater", "6quater"),
                           ("Art. 4 BIS. Objet.", "Art. 4 BIS", "4bis"),
                           ("Art. 5bis. X", "Art. 5bis", "5bis")):
        h = labels.heading(line)
        assert (h["label_raw"], h["key"]) == (raw, key)


def test_german_range_is_not_a_suffix():
    for line in ("Art. 5 bis 7 - Diese Artikel", "Artikel 6 bis 8 Die Artikel"):
        assert (labels.heading(line) or {}).get("key") not in {"5bis", "6bis"}
    assert labels.heading("Art. 5 bisher") is None


def test_swiss_range_heading():
    assert ch_labels.head_label("# Art. 5 bis 7") != "Art. 5 bis"
    assert ch_labels.head_label("# Art. 25 bis") == "Art. 25 bis"
    assert ch_labels.head_label("# Art. 4e") == "Art. 4e"
