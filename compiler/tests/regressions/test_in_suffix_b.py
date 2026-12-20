"""FLAG-20206: the statutory suffix belongs to the address."""
import unittest

from importlib.util import find_spec
from unittest import SkipTest

if find_spec('compiler.frontends.courts') is None:
    raise SkipTest('requires compiler.frontends.courts checkout')

from compiler.frontends.courts.families import family, jx

if family("in-sc") is None:
    raise unittest.SkipTest("requires IN-SC family")


class IndianLocator(unittest.TestCase):
    def spans(self, text):
        return [c['raw'] for c in jx.extract(text, family('in-sc'))['citations']]

    def test_suffix(self):
        for locator in ('Section 43-A', 'Article 31-A', 'Section 120-B(1)',
                        'Sections 43-A and 44-B'):
            with self.subTest(locator=locator):
                self.assertEqual(self.spans('See ' + locator + '.'), [locator])

    def test_existing_forms(self):
        for locator in ('Section 43A', 'Section 43 (1) (a)'):
            self.assertEqual(self.spans(locator), [locator])

    def test_word_not_suffix(self):
        self.assertEqual(self.spans('Section 43-Additional'), ['Section 43'])


if __name__ == '__main__':
    unittest.main()
