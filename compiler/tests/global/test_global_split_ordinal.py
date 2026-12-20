"""Printed ordinal separators: preserve span, distinguish order from external law."""
import unittest
from tlg_expected import known
from unittest.mock import patch
import test_global_code_tail as tail
from test_global_printed_id import frontend
from test_global_order_labels import family, pilot


NUMBERS = ('1er', '1ER', '1 er', '1 ER', '1\u00a0er', '1 erbis', '1 erter')


class SplitOrdinal(unittest.TestCase):
    @known("FLAG-40223")
    def test_heading(self):
        be = frontend('multilang.labels')
        for n in NUMBERS:
            with self.subTest(n=n):
                raw = 'Art. ' + n
                item = be.heading(raw + '. Objet.')
                self.assertTrue(item)
                self.assertEqual((item['label_raw'], item['key']),
                                 (raw, '1' + n.lower().split('er')[1]))

    @known("FLAG-40224")
    def test_transfer(self):
        ch = frontend('multilang.ch_labels')
        for n in NUMBERS + ('1er bis', '1er BIS', '25 bis', '42 ter'):
            for end in ('.', ': Objet'):
                with self.subTest(n=n, end=end):
                    raw = 'Art. ' + n
                    self.assertIn(ch.head_label('# ' + raw + end), (None, raw))
        self.assertEqual(ch.head_label('# Art. 5 bis 7'), 'Art. 5 bis 7')

    @known("FLAG-40225")
    def test_extent(self):
        for use_pilot in (False, True):
            scan = tail.Successor().scans(use_pilot)
            for n in NUMBERS + ('1\nerbis', '1\ner'):
                with self.subTest(pilot=use_pilot, n=n):
                    address = 'article ' + n
                    self.assertEqual(scan(address + ','), [(0, len(address))])
            for prose in ('reste applicable', 'est modifié', 'erroné', 'entre en vigueur'):
                with self.subTest(pilot=use_pilot, prose=prose):
                    self.assertEqual(scan('article 1 ' + prose), [(0, 9)])

    @known("FLAG-40227")
    def test_own_order(self):
        for scan in (family, pilot):
            for n in NUMBERS[:5]:
                for gap in (' ', '\n'):
                    text = ('DECIDE :' + gap + 'ARTICLE ' + n + ' : - Renvoi à l’article 3 du code civil.'
                            + gap + 'ARTICLE 2 : - Notification.')
                    with self.subTest(scan=scan.__name__, n=n, gap=gap):
                        self.assertEqual(scan(text), {text.index('article 3')})

    def test_external(self):
        for scan in (family, pilot):
            for n in NUMBERS[:5]:
                text = ('Le code dispose : «\nARTICLE ' + n +
                        ' : - Objet.\nARTICLE 2 : - Champ. »')
                with self.subTest(scan=scan.__name__, n=n):
                    self.assertEqual(scan(text), {text.index('ARTICLE 1'), text.index('ARTICLE 2')})

    def test_dissent(self):
        from test_global_opinion_quote import CASES, CHECKS, probe
        for frame, marker in list(CASES.items()):
            token = marker + ' · « Art. 1\nerbis. »'
            with self.subTest(frame=frame), patch.dict(CASES, {frame: token}):
                self.assertFalse(probe(frame, None))
                for fault, check in CHECKS.items():
                    self.assertIn(check, probe(frame, fault))
