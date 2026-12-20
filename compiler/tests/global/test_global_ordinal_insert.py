"""An ordinal and a Latin insertion can coexist. Never cite a shorter neighbour."""
import unittest
from tlg_expected import known
from unittest.mock import patch
from test_global_printed_id import frontend


SUFFIXES = ('bis', 'ter', 'quater', 'septies')


def variants(suffix):
    return ('1er' + suffix, '1er ' + suffix, '1er ' + suffix.upper(),
            '1er' + suffix.title())


def check_token(marker):
    return marker + ' · « article 1erbis »'


class OrdinalInsert(unittest.TestCase):
    @known("FLAG-40182")
    def test_spelling(self):
        labels = frontend('multilang.labels')
        for suffix in SUFFIXES:
            for number in variants(suffix):
                with self.subTest(number=number):
                    raw = 'Art. ' + number
                    item = labels.heading(raw + '. Objet.')
                    self.assertIsNotNone(item)
                    self.assertEqual((item['label_raw'], item['key']), (raw, '1' + suffix))

    @known("FLAG-40183")
    def test_swiss_transfer(self):
        ch = frontend('multilang.ch_labels')
        for number in [n for s in SUFFIXES for n in variants(s)] + ['1er/2', '1er bis/2']:
            with self.subTest(number=number):
                raw = 'Art. ' + number
                self.assertIn(ch.head_label('# ' + raw), (None, raw))

    def check_fr(self, scan):
        for number in ['1er', '1 bis'] + [n for s in SUFFIXES for n in variants(s)]:
            token = 'article ' + number
            with self.subTest(number=number):
                self.assertEqual(scan('« ' + token + ' ».'), [token])
        for number in ['1er/2', '1er bis/2']:
            token = 'article ' + number
            with self.subTest(number=number):
                self.assertIn(scan('« ' + token + ' ».'), ([], [token]))

    @known("FLAG-40184")
    def test_family(self):
        f = frontend('courts.families.fam_fr')
        j = frontend('courts.families.jx')
        self.check_fr(lambda t: [t[m['start']:m['end']] for m in j.citations(t, f.leg, f.case)
                                 if m['type'] == 'leg'])

    def test_pilot(self):
        p = frontend('p6courts.cites')
        self.check_fr(lambda t: [t[a:b] for a, b, _, k, _ in p.find('fr-cass', t) if k == 'legislation'])

    def test_dissent(self):
        from test_global_opinion_quote import CASES, CHECKS, probe
        for frame, marker in list(CASES.items()):
            with self.subTest(frame=frame), patch.dict(CASES, {frame: check_token(marker)}):
                self.assertFalse(probe(frame, None))
                for fault, check in CHECKS.items():
                    self.assertIn(check, probe(frame, fault))
