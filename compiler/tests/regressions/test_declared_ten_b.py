"""Declared bare article runs in parallel versions of an exchange of notes."""
import pytest
pytest.importorskip("compiler.frontends.un_pdf")
import unittest


class DeclaredRun(unittest.TestCase):
    def numbers(self, intro, n=10):
        from compiler.frontends.un_pdf.adapter import headings
        body = ''.join(f'{i}.    Text of provision.\n' for i in range(1, n+1))
        raw = (intro + '\n' + body + '2. In reply.\n').encode()
        return [v[2] for v in headings(raw, lambda _: False)]

    def test_english(self):
        self.assertEqual(self.numbers('composed of ten\narticles the text of which is as follows'),
                         list(range(1, 11)))

    def test_french(self):
        self.assertEqual(self.numbers('en dix\narticles dont la teneur est reproduite ci-dessous'),
                         list(range(1, 11)))

    def test_undeclared_list(self):
        self.assertFalse(self.numbers('Items to be discussed:'))

    def test_broken_sequence_not_certified(self):
        self.assertNotEqual(self.numbers('composed of ten\narticles', 8), list(range(1, 11)))
