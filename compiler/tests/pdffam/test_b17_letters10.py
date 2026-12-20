"""A lone C, D, L or M designation is a letter, not a Roman number (B1.7 spot 3)."""
from compiler.frontends.pdffam.labels import label_steps, label_number


def test_part_c_is_a_letter():
    cls = [("division", 1, "PART C", "C"), ("division", 1, "PART I", "I"), ("division", 1, "PART II", "II")]
    assert label_steps(cls, 3, 0.6) is None


def test_roman_still_read():
    assert label_number("IV") == 4
    assert label_number("XC") == 90
    cls = [("division", 1, "PART C", "CI"), ("division", 1, "PART I", "CII"), ("division", 1, "PART CIII", "CIII")]
    assert label_steps(cls, 3, 0.6) == "first:part=101"
