"""An article number alone cannot distinguish two treaty authorities."""
import unittest
from test_global_printed_id import frontend


class TreatyExtent(unittest.TestCase):
    def test_nl(self):
        cites = frontend('p6courts.cites')
        jx = frontend('courts.families.jx')
        f = frontend('courts.families.fam_nl')
        for join in (' ', ' van het '):
            for name in ('EVRM', 'VWEU', 'VWEUextra'):
                label = 'artikel 49' + join + name
                text = '« ' + label + ' ». '
                # An open vocabulary may keep an unfamiliar token intact.
                allowed = [[label]]
                if name.endswith('extra'):
                    allowed.append(['artikel 49'])
                with self.subTest(label=label, reader='family'):
                    self.assertIn([text[m['start']:m['end']] for m in
                                      jx.citations(text, f.leg, f.case) if m['type'] == 'leg'],
                                     allowed)
                with self.subTest(label=label, reader='pilot'):
                    self.assertIn([text[a:b] for a, b, _, kind, _ in
                                      cites.find('nl-hr', text) if kind == 'legislation'],
                                     allowed)
