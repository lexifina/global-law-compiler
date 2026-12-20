"""Keep internal spacing in printed titles but leave separator blanks to source."""
import unittest
from tlg_expected import known
from test_global_printed_id import frontend


class CodeExtent(unittest.TestCase):
    def check(self, scan):
        for title in ('code civil', 'code de procédure pénale', 'code  civil'):
            token = 'article 3 du ' + title
            for after in (';', ' ;', '  ;', ' ,', ' .'):
                text = token + after + ' suite'
                with self.subTest(text=text):
                    self.assertIn((0, len(token), token), scan(text))

    @known("FLAG-40222")
    def test_family(self):
        jx = frontend('courts.families.jx')
        fr = frontend('courts.families.fam_fr')
        self.check(lambda t: [(x['start'], x['end'], x['raw'])
                              for x in jx.citations(t, fr.leg, fr.case)])

    def test_pilot(self):
        p = frontend('p6courts.cites')
        self.check(lambda t: [(a, b, t[a:b]) for a, b, _, role, _ in p.find('fr-cass', t)
                              if role == 'legislation'])
