"""A stop can be punctuation or introduce a third component. Never emit the parent."""
import unittest
from tlg_expected import known
from test_global_printed_id import frontend


class MixedEndpoint(unittest.TestCase):
    @known("FLAG-40195")
    def test_projection(self):
        jx = frontend('courts.families.jx')
        fr = frontend('courts.families.fam_fr')
        for join in ('‑', '–', '−'):
            for suffix in ('', '.3'):
                token = 'article 132' + join + '2' + suffix
                with self.subTest(token=token):
                    text = 'Vu ' + token + '.'
                    hits = [x['raw'] for x in jx.citations(text, fr.leg, fr.case)
                            if x['start'] == 3]
                    self.assertIn(hits, ([], [token]))
