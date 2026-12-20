"""Label boundary with Khmer, Lao and Myanmar digits (cases taken from held headings:
Khmer "មាត្រា ៣០.", Lao "ມາດຕາ 1.", Myanmar "ပုဒ်မ ၃၅၊"). A digit after a digit is never a boundary;
punctuation, a space or a letter of the script after the number is."""
import pytest

from compiler.frontends.common.enacted_spans import _boundary_ok

CASES = [
    ("មាត្រា១២ ក", "មាត្រា១", False),
    ("មាត្រា១២ ក", "មាត្រា១២", True),
    ("មាត្រា៣០. _", "មាត្រា៣០", True),
    ("មាត្រា ១២ក", "មាត្រា ១២", True),
    ("ມາດຕາ 12 ສາ", "ມາດຕາ 1", False),
    ("ມາດຕາ 1. ຮັບ", "ມາດຕາ 1", True),
    ("ມາດຕາ9;", "ມາດຕາ9", True),
    ("ပုဒ်မ ၂၀ အရ", "ပုဒ်မ ၂", False),
    ("ပုဒ်မ ၂၀ အရ", "ပုဒ်မ ၂၀", True),
    ("ပုဒ်မ ၃၅၊ ပုဒ်မခွဲ", "ပုဒ်မ ၃၅", True),
]


@pytest.mark.parametrize("line,label,expected", CASES)
def test_boundary_khmer_lao_myanmar_digits(line, label, expected):
    i = line.find(label)
    assert i >= 0
    assert _boundary_ok(line, i, i + len(label)) is expected
