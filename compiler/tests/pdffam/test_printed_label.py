"""label_raw is the label as printed; keys keep the canonical label (C06_labels, probe3 s00)."""
from compiler.frontends.pdffam.labels import classify, printed_label, canon


def test_printed_label_keeps_dash():
    assert classify("PART- I")[2] == "PART I"
    assert printed_label("PART- I") == "PART- I"
    assert printed_label("PART -III") == "PART -III"
    assert printed_label("CHAPTER \u2013 I") == "CHAPTER \u2013 I"


def test_plain_label_unchanged():
    assert printed_label("CHAPTER I") == "CHAPTER I"
    assert printed_label("Section 5. Short title") == classify("Section 5. Short title")[2]
    assert printed_label("body text") is None


def test_key_step_uses_canonical_form():
    assert canon(classify("PART -III")[2]) == canon(classify("PART III")[2]) == "part iii"


def test_tight_hyphen_label_kept_as_printed():
    assert classify("CHAPTER-II")[2] == "CHAPTER II"
    assert printed_label("CHAPTER-II") == "CHAPTER-II"
