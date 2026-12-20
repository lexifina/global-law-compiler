"""A short regulation address needs more context than a dotted hierarchy."""
import unittest
from tlg_expected import known
import test_global_code_tail as tail


class QualifiedP(unittest.TestCase):
    @known("FLAG-40214")
    def test_regulation(self):
        for pilot in (False, True):
            scan = tail.Successor().scans(pilot)
            for prefix in ('', '§ ٣ — « '):
                with self.subTest(pilot=pilot, prefix=prefix):
                    target = 'article P.2'
                    text = prefix + target + ' du présent règlement'
                    self.assertTrue(any(i == len(prefix) and j >= i + len(target)
                                        for i, j in scan(text)))

    def test_page(self):
        for pilot in (False, True):
            scan = tail.Successor().scans(pilot)
            for text in ('article p.2 du présent règlement', 'article P.2 du livre'):
                with self.subTest(pilot=pilot, text=text):
                    self.assertEqual([], scan(text))
