"""Printed ranges must not become a single unconditional parent reference."""
import unittest
from tlg_expected import known
from test_global_printed_id import frontend


class RangeScope(unittest.TestCase):
    def check(self, scan):
        for token in ('Art. 16–21', 'Art. 16−21', 'Art. 16-21'):
            with self.subTest(token=token):
                text = 'Vu ' + token + '.'
                matches = [text[a:b] for a, b in scan(text) if a == 3]
                if token == 'Art. 16-21':
                    self.assertEqual(matches, [token])
                else:
                    self.assertIn(matches, ([], [token]))

    @known("FLAG-40207")
    def test_family_projection(self):
        jx = frontend('courts.families.jx')
        fr = frontend('courts.families.fam_fr')
        self.check(lambda t: [(x['start'], x['end'])
                              for x in jx.citations(t, fr.leg, fr.case)])

    @known("FLAG-40196")
    def test_pilot_projection(self):
        p = frontend('p6courts.cites')
        self.check(lambda t: [(i, j) for i, j, _, role, _ in p.find('fr-cass', t)
                              if role == 'legislation'])
