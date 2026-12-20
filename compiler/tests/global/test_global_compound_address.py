"""A numeric continuation isn't the end of a printed address.
Operational provider projections; the structural controls do not require providers.
"""
import unittest
from tlg_expected import known
from unittest.mock import patch
from test_global_printed_id import frontend
from test_global_opinion_quote import CASES, CHECKS, probe
from test_global_enacted_anchor import read, enacted_spans


class Compound(unittest.TestCase):
    def test_frames(self):
        with patch.dict(CASES, {k: v + ' «Article L. 224‑3‑2»' for k, v in CASES.items()}):
            for case in CASES:
                with self.subTest(case=case):
                    self.assertFalse(probe(case, None))
                for fault, check in CHECKS.items():
                    with self.subTest(case=case, fault=fault):
                        self.assertIn(check, probe(case, fault))

    def check_tokens(self, scanner):
        for token in ('article 132–2', 'article 32‑11', 'article L. 224‑6',
                      'article R. 224‑3', 'article L. 224‑3‑2', 'article L. 224‑4',
                      'article 1017-12', 'article 1.1.1-9', 'article 5.27'):
            with self.subTest(token=token):
                hits = scanner(token)
                if hits or token.isascii():
                    self.assertEqual(hits, [token])

    @known("FLAG-40195")
    def test_family(self):
        jx = frontend('courts.families.jx')
        fr = frontend('courts.families.fam_fr')
        self.check_tokens(lambda t: [t[x['start']:x['end']]
                                     for x in jx.citations(t, fr.leg, fr.case)])

    def test_pilot(self):
        cites = frontend('p6courts.cites')
        self.check_tokens(lambda t: [t[a:b] for a, b, _, role, _ in cites.find('fr-cass', t)
                                     if role == 'legislation'])

    @unittest.skipIf(enacted_spans is None, 'requires provider')
    @known("FLAG-40197")
    def test_continuation(self):
        for join in ('.', '-', '‑', '–'):
            for n in ('1017', '1018'):
                label = 'Article ' + n
                body = label + join + '12 term'
                with self.subTest(body=body):
                    self.assertEqual(read(body, label), body)
                    self.assertEqual(read(body, label + join + '12'), 'term')

    @unittest.skipIf(enacted_spans is None, 'requires provider')
    @known("FLAG-40198")
    def test_quoted_object(self):
        for left, right in [('«', '»'), ('“', '”'), ('"', '"')]:
            body = left + 'Article 3' + right + ' is replaced.'
            with self.subTest(body=body):
                self.assertEqual(read(body, 'Article 3'), body)
