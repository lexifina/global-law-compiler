"""UAX #15 section 1.2 and W3C charmod-norm section 2.2: NFKC is a compatibility
fold that erases distinctions of format, and a superscript digit becomes a plain
digit. In Estonian, Latvian and similar legislation a superscript is part of the
printed section number (an inserted section 24 superscript 2 sits between 24 and
25), so the fold must never reach a provision label or the hashed words.
Measured on estonia-law.git HEAD: 35,050 section labels in 389 acts, 7,936 with a
superscript, 365 same-act pairs that NFKC would merge (EXP-30218).
"""
import unicodedata
import unittest

import pytest

# Same-act pairs found in the census; each pair is two different sections.
PAIRS = [("\u00a7 242", "\u00a7 24\u00b2"), ("\u00a7 81", "\u00a7 8\u00b9"),
         ("\u00a7 151", "\u00a7 15\u00b9"), ("\u00a7 7\u00b9", "\u00a7 71"),
         ("320.\u00b9 pants", "320.1 pants")]


class TestCensusPairs(unittest.TestCase):
    def test_nfkc_would_merge(self):
        # The hazard the tests below guard against is real.
        for a, b in PAIRS:
            self.assertEqual(unicodedata.normalize("NFKC", a), unicodedata.normalize("NFKC", b))

    def test_norm_text_keeps_them_apart(self):
        canon = pytest.importorskip("compiler.ids.canon")
        for a, b in PAIRS:
            with self.subTest(a=a):
                self.assertNotEqual(canon.norm_text(a), canon.norm_text(b))
                self.assertEqual(canon.norm_text(a), unicodedata.normalize("NFC", a))

    def test_ee_label_key(self):
        labels = pytest.importorskip("compiler.frontends.ee_git.labels")
        for a, b in PAIRS[:4]:
            with self.subTest(a=a):
                ka, kb = labels.canon(a), labels.canon(b)
                self.assertIsNotNone(ka)
                self.assertIsNotNone(kb)
                self.assertNotEqual(ka, kb)
        self.assertEqual(labels.canon("\u00a7 24\u00b2"), "24_2")
        self.assertEqual(labels.canon("\u00a7 242"), "242")


if __name__ == "__main__":
    unittest.main()
