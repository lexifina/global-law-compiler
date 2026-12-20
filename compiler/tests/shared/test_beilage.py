"""German-language captions, including the flattened Belgian journal."""
import unittest

from compiler.tests.shared.absorb import match_line
from compiler.frontends.common.boundaries import Point, split_points


class Beilage(unittest.TestCase):
    def test_tokens(self):
        for s in ('Beilage', 'BEILAGE II', 'Beilage 2', 'Anlage 1', 'Anhang A',
                  'Beilage Paritätische Kommission Kollektives Arbeitsabkommen'):
            with self.subTest(s=s):
                self.assertEqual(match_line(s)[0], 'annex')

    def test_journal(self):
        prefix = 'Gegeben zu Brüssel. '
        text = prefix + 'Beilage Paritätische Kommission Kollektives Arbeitsabkommen'
        self.assertEqual(split_points(text, 'de', 'BE', True, host='signature'),
                         (Point(len(prefix.encode()), 'annex'),))

    def test_references(self):
        for s in ('Beilage ist beizulegen.', 'Beilagen', 'Beilage 1 gilt auch hier.',
                  'Beilage zur Verordnung', 'Beilageblatt', 'Beilage 2 der Richtlinie',
                  'gemäß Beilage A'):
            with self.subTest(s=s):
                self.assertFalse(match_line(s))
                self.assertFalse(split_points('Die Regel gilt.\n' + s, 'de', 'AT', True))
