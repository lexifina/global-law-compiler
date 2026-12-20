"""Operational transfer probes. French plural article series in a judicial quote."""
import unittest
from tlg_expected import known
from unittest.mock import patch
from test_global_printed_id import frontend
from test_global_opinion_quote import CASES, CHECKS, probe


SERIES = {
    "LU act": "articles 105,109 et 110",
    "ML code": "articles 881 , 885 et 891",
    "MG decree": "articles 15\n\nà 19",
    "MR act": "articles11, 12 et 13",
    "ML glued": "articles174, 175 et 176",
    "MG glued": "articles38 et 39",
    "LU regulation": "articles 535, 536, 537 et 538",
    "MG act": "articles 691 à 704",
    "ML act": "articles 14, 15,16, 17 et 18",
}


class Series(unittest.TestCase):
    def test_frames(self):
        with patch.dict(CASES, SERIES):
            for case in CASES:
                with self.subTest(case=case):
                    self.assertFalse(probe(case, None))
                for fault, check in CHECKS.items():
                    with self.subTest(case=case, fault=fault):
                        self.assertIn(check, probe(case, fault))

    def check(self, scan):
        for country, token in SERIES.items():
            with self.subTest(country=country):
                self.assertEqual(scan('visés aux «' + token + '».'), [token])
        for token in ("articles 2, 3, L. 10", "articles 2, 3 à R. 5",
                      "articles 2, 3, 4 bis"):
            with self.subTest(existing=token):
                self.assertEqual(scan(token), [token])
        self.assertEqual(scan("articles 14 et 15,1a déclaration"),
                         ["articles 14 et 15"])
        for tail in (',2e alinéa', ',25 %', ',2024 euros'):
            with self.subTest(tail=tail):
                self.assertEqual(scan('article 5' + tail), ['article 5'])

    @known("FLAG-40204")
    def test_family(self):
        jx = frontend('courts.families.jx')
        fr = frontend('courts.families.fam_fr')
        self.check(lambda t: [t[x['start']:x['end']]
                              for x in jx.citations(t, fr.leg, fr.case)])

    def test_pilot(self):
        cites = frontend('p6courts.cites')
        self.check(lambda t: [t[a:b] for a, b, _, role, _ in cites.find('fr-cass', t)
                              if role == 'legislation'])
