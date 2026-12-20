"""S7: EUR-Lex CELEX numbers and consolidation example 01964L0432-20150101.

Instrument candidates only. An instrument hit cannot certify an expression.
"""
import unittest
from types import SimpleNamespace

from compiler.frontends.fmx import adapter

BASE = 'https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX'
ACT = '31964L0432'


class WorkCandidates(unittest.TestCase):
    def link(self, uri, own='-'):
        elem = SimpleNamespace(name='LINK', attrs={'URI': uri})
        row = adapter.resolve(elem, {ACT, '12016E/TXT', '12016M/TXT'}, own)
        self.assertEqual(row['uri'], uri)
        return row

    def test_original(self):
        for sep in (':', '%3A'):
            self.assertEqual(self.link(BASE + sep + ACT)['resolution'], 'resolved')

    def test_consolidation(self):
        row = self.link(BASE + ':01964L0432-20150101')
        self.assertNotEqual(row['resolution'], 'not_held')
        if row.get('target_instrument'):
            self.assertEqual(row['target_instrument'], adapter.work_of(ACT))

    def test_treaties(self):
        for treaty in ('12016E/TXT', '12016M/TXT'):
            with self.subTest(treaty=treaty):
                row = self.link(BASE + ':' + treaty)
                self.assertNotEqual(row['resolution'], 'not_held')
                if row.get('target_instrument'):
                    self.assertEqual(row['target_instrument'], adapter.work_of(treaty))
        self.assertFalse(self.link(BASE + ':12016ME/TXT').get('target_instrument'))

    def test_other_authority(self):
        for own in ('-', ACT):
            with self.subTest(own=own):
                row = self.link('https://example.org/?uri=CELEX:' + ACT, own)
                self.assertNotIn(row['resolution'], ('resolved', 'self'))
                self.assertFalse(row.get('target_instrument'))

    def test_eli_case_does_not_raise(self):
        self.link('https://data.europa.eu/eli/DIR/1964/432/oj')
