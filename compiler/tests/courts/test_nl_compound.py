"""FLAG-20229: the capital suffix of the second part of a Dutch compound article number (2:33A) belongs to
the number; a word printed against it (2:33Algemene) does not. Extent rule as everywhere: locators and the
act name that follow stay in the citation."""
from importlib.util import find_spec
import unittest

if find_spec('compiler.frontends.courts') is None:
    raise unittest.SkipTest('requires courts checkout')

from compiler.frontends.courts.families import family, jx


class CompoundUpper(unittest.TestCase):
    def raws(self, court, text):
        return [c['raw'] for c in jx.extract(text, family(court))['citations'] if c['type'] == 'leg']

    def test_cases(self):
        for court in ('nl-rvs', 'nl-crvb'):
            for text, want in (('artikel 2:33A van de APV;', 'artikel 2:33A van de APV'),
                               ('Artikel 2:33F, tweede lid;', 'Artikel 2:33F, tweede lid'),
                               ('artikel 2:33E;', 'artikel 2:33E'),
                               ('artikel 8:69a Awb;', 'artikel 8:69a Awb'),
                               ('artikel 2:33Algemene wet;', 'artikel 2:33'),
                               ('artikel 2:33 Algemene wet;', 'artikel 2:33 Algemene'),
                               ('artikel 23A;', 'artikel 23A')):
                with self.subTest(court=court, text=text):
                    self.assertEqual(self.raws(court, text), [want])


if __name__ == '__main__':
    unittest.main()
