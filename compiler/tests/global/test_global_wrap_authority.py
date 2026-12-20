"""A deep hanging indent can still carry the authority, not a new paragraph."""
import unittest
from tlg_expected import known

from test_global_printed_id import frontend


class Authority(unittest.TestCase):
    @known("FLAG-40171")
    def test_court_wrap(self):
        fam = frontend('courts.families.fam_de')
        jx = frontend('courts.families.jx')
        head = 'Art. 3 Abs. 1'
        for gap in (' ', '\n' + ' ' * 12, '\n' + ' ' * 14, '\n' + ' ' * 15, '\n\n'):
            with self.subTest(gap=gap):
                raw = head + gap + 'GG'
                text = '理由: ' + raw + '.'
                hits = [text[m['start']:m['end']] for m in jx.citations(text, fam.leg, fam.case)
                        if m['type'] == 'leg']
                self.assertEqual(hits, [head if gap == '\n\n' else raw])
