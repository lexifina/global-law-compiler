"""J4 to L0: detect a printed reference, not a particular treaty version."""
import unittest
from tlg_expected import known
from test_global_printed_id import frontend


class TreatyFallback(unittest.TestCase):
    @known("FLAG-40210")
    def test_printed(self):
        ad = frontend('courts.adapter')
        for number in ('23(3)', '27', '27(1)', '27(2)', '30', '30(2)', '30(3)',
                       '33(2)', '39', '71(1)(d)', '111(1)(d)'):
            token = 'Article ' + number + ' of the Treaty'
            with self.subTest(token=token):
                head = 'RULING\n\n1. The court considers '
                source = (head + token + '.\n\nDISPOSITION\n\n2. Costs reserved.').encode()
                out = {}
                meta = dict(decision_id='test', retrieved_at='2024-01-01T00:00:00Z')
                ad.emit(out, 'eac-eacj', meta, 'doc.txt', source, ad.ident.Minter(), 'fixture')
                spans = [r['span'][1:] for r in out.get('reference', [])]
                self.assertTrue(any(i == len(head) and j >= i + len(token.split(' of')[0])
                                    for i, j in spans), spans)
