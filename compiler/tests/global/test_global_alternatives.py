"""Printed lists, alternative members and ordinal subaddresses (operational)."""
import unittest
from tlg_expected import known
from unittest.mock import patch
from test_global_printed_id import frontend
from test_global_opinion_quote import CASES, CHECKS, probe


LISTS = (
    'ARTICLES 1134, ET 1156', 'ARTICLES 6, 7, ET 8',
    'ARTICLES 179 OU 180', 'articles 30 ou 30-1', 'ARTICLES 35 OU 35-A',
    'articles 393 à\n397, ou 400', 'articles L. 2213-1, L.\n2213-2, et L. 2512-14',
    'articles 44, 47 ou 48', 'articles 12, 13, et 39', 'articles 5 ou 6',
)
ORDINALS = (
    'article 5, 4e alinéa', 'article 14, 3e alinéa', 'article 5, 1er alinéa',
    'article 4, 2ième alinéa', 'article 7, 3e tiret', 'article 17, 2e phrase',
    'article 6, 4e alinéa',
)


class Alternatives(unittest.TestCase):
    def test_frames(self):
        with patch.dict(CASES, {k: v + ' «articles 44, 47 ou 48»' for k, v in CASES.items()}):
            for case in CASES:
                with self.subTest(case=case):
                    self.assertFalse(probe(case, None))
                for fault, check in CHECKS.items():
                    with self.subTest(case=case, fault=fault):
                        self.assertIn(check, probe(case, fault))

    def check(self, scan):
        for token in LISTS + ('articles 1er et 2', 'articles 2, 3, 4'):
            with self.subTest(series=token):
                self.assertEqual(scan('«' + token + '»'), [token])
        for token in ('ARTICLES 150 QUATER ET 150 QUINQUIES',
                      'ARTICLES 1844 BIS ET 1845 BIS', 'ARTICLES 115 BIS ET 208-3',
                      'ARTICLES 119BIS ET 109.1-2', 'ARTICLES 204 BIS ET 119 BIS',
                      'ARTICLES 15TER OU 16', 'article 1649 septies F'):
            with self.subTest(suffix=token):
                self.assertEqual(scan(token), [token])
        with self.subTest(local="Paris"):
            text = "article P.2 du\nprésent règlement"
            self.assertTrue(any(x.startswith("article P.2") for x in scan(text)))
        with self.subTest(compact="LU"):
            token = "articles 105,105bis,109, et 127"
            self.assertEqual(scan(token), [token])
        for token in ORDINALS:
            with self.subTest(subaddress=token):
                # Keep the parent or the full qualifying phrase, not a bare ordinal.
                self.assertIn(scan(token), ([token.split(',')[0]], [token]))
        for tail in (' ou 25 %', ' ou 3 ans', ', ou 18 euros'):
            with self.subTest(amount=tail):
                self.assertEqual(scan('articles 2, 3' + tail), ['articles 2, 3'])

    @known("FLAG-40216")
    def test_family(self):
        jx = frontend('courts.families.jx')
        fr = frontend('courts.families.fam_fr')
        self.check(lambda t: [x['raw'] for x in jx.citations(t, fr.leg, fr.case)])

    def test_pilot(self):
        p = frontend('p6courts.cites')
        self.check(lambda t: [t[a:b] for a, b, _, role, _ in p.find('fr-cass', t)
                              if role == 'legislation'])
