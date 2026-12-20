"""A qualified member should not hide the following article (operational FR)."""
import unittest
from tlg_expected import known
from test_global_printed_id import frontend


class Resume(unittest.TestCase):
    def check(self, scan):
        for qual in ('3e alinéa', '2e phrase', '1er tiret'):
            for join in ('et', 'ou'):
                token = f'articles 11, {qual}, {join} 12bis'
                with self.subTest(token=token):
                    self.assertEqual(scan('«' + token + '»'), [token])
        for suffix in ('bis', 'ter', 'quater'):
            token = f'articles 105,105{suffix},109, et 127'
            with self.subTest(token=token):
                self.assertEqual(scan(token), [token])
        for tail in (',25 %', ',2024 euros', ', 3e alinéa, ou 3 ans'):
            with self.subTest(tail=tail):
                self.assertIn(scan('articles 4, 5' + tail),
                              (['articles 4, 5'], ['articles 4, 5, 3e alinéa']
                               if 'alinéa' in tail else ['articles 4, 5']))
        for tail in ('p.2 du présent règlement', 'P.2 du livre'):
            with self.subTest(page=tail):
                self.assertFalse(scan('article ' + tail))

    @known("FLAG-40193")
    def test_family(self):
        jx = frontend('courts.families.jx')
        fr = frontend('courts.families.fam_fr')
        self.check(lambda t: [x['raw'] for x in jx.citations(t, fr.leg, fr.case)])

    def test_pilot(self):
        p = frontend('p6courts.cites')
        self.check(lambda t: [t[a:b] for a, b, _, role, _ in p.find('fr-cass', t)
                              if role == 'legislation'])
