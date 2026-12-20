"""FLAG-20213: components in a printed statutory reference are significant."""
from importlib.util import find_spec
import unittest

if find_spec('compiler.frontends.courts') is None:
    raise unittest.SkipTest('requires courts checkout')

from compiler.frontends.courts.families import family, jx

if family("in-sc") is None:
    raise unittest.SkipTest("requires IN-SC family")


class PrintedComponents(unittest.TestCase):
    def check(self, text, expected):
        raw = 'See ' + text + '.'
        refs = jx.extract(raw, family('in-sc'))['citations']
        self.assertEqual([r['raw'] for r in refs], [expected])
        self.assertEqual(raw[refs[0]['start']:refs[0]['end']], expected)

    def test_letter_components(self):
        for text in ('Section 13(J)(e) of the Act', 'Rule 12(A) of the General Rules',
                     'Section 17(1)(A) of the Act'):
            with self.subTest(text=text):
                self.check(text, text)

    def test_printed_dashes(self):
        for text in ('Rule 1‑A(2)', 'Section 32 to Section 32–R of the Tenancy Act'):
            with self.subTest(text=text):
                self.check(text, text)

    def test_boundaries(self):
        for tail in ('–Additional', '‑Appeal', ' (Note)', ' (Title)'):
            with self.subTest(tail=tail):
                self.check('Section 13' + tail, 'Section 13')
        self.check('Rule 1-A(2)', 'Rule 1-A(2)')
