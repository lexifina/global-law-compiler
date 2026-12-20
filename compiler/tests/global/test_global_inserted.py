"""Inserted articles: parsing a label and citing it must agree on its extent."""
import unittest
from tlg_expected import known
import unicodedata
from unittest.mock import patch

from test_global_printed_id import frontend


class Inserted(unittest.TestCase):
    def test_number_and_lexicon(self):
        from importlib import import_module
        try:
            lex = import_module('compiler.frontends.common.latin_ordinals')
        except ModuleNotFoundError as exc:
            if exc.name not in ('compiler', 'compiler.frontends', 'compiler.frontends.common',
                                'compiler.frontends.common.latin_ordinals'):
                raise
            self.skipTest('shared ordinals not installed')
        for digit, words in [('๓', lex.TH), ('٣', lex.AR_BIS),
                             ('3', ('quáter', 'qua\u0301ter', 'terdecies'))]:
            for word in words:
                for gap in ('', ' '):
                    with self.subTest(word=word, gap=gap):
                        expected = lex.canonical(word)
                        self.assertIsNotNone(expected)
                        self.assertEqual(lex.split_number(digit+gap+word), (digit, expected))
                        self.assertIsNone(lex.split_number(digit+gap+word+'x'))

    def test_transfer(self):
        from test_global_opinion_quote import probe, CASES, CHECKS
        for i, (frame, marker) in enumerate(list(CASES.items())):
            suffix = ('๓ทวิ', '٣ مكرراً', '3qua\u0301ter', '3terdecies')[i % 4]
            suffix = unicodedata.normalize("NFC", suffix)
            with self.subTest(frame=frame), patch.dict(CASES, {frame: marker+' · '+suffix}):
                self.assertFalse(probe(frame, None))
                for fault, check in CHECKS.items():
                    self.assertIn(check, probe(frame, fault))

    @known("FLAG-40173")
    def test_heading(self):
        labels = frontend('multilang.labels')
        for suffix in ('bis', 'ter', 'quater', 'novies', 'undecies', 'duodecies',
                       'terdecies', 'quaterdecies', 'vicies'):
            with self.subTest(suffix=suffix):
                label = 'Article 4'+suffix
                got = labels.heading(label+'. Objet.')
                self.assertIsNotNone(got)
                self.assertEqual((got['label_raw'], got['key']), (label, '4'+suffix))

    def check_cites(self, scan):
        for suffix in ('bis', 'ter', 'quater', 'novies', 'undecies', 'duodecies',
                       'terdecies', 'quaterdecies', 'vicies'):
            for gap in ('', ' '):
                with self.subTest(suffix=suffix, gap=gap):
                    label = 'article 4'+gap+suffix
                    self.assertEqual(scan('« '+label+' ». '), [label])

    def test_pilot(self):
        p = frontend('p6courts.cites')
        self.check_cites(lambda t: [t[a:b] for a, b, _, k, _ in p.find('fr-cass', t)
                                    if k == 'legislation'])

    @known("FLAG-40175")
    def test_family(self):
        f = frontend('courts.families.fam_fr')
        j = frontend('courts.families.jx')
        self.check_cites(lambda t: [t[m['start']:m['end']] for m in j.citations(t, f.leg, f.case)
                                    if m['type'] == 'leg'])
