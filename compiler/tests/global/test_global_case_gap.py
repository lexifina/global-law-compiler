"""Transfer the intra-locator typesetting guard from acts to decisions."""
import unittest
from tlg_expected import known
from test_global_printed_id import frontend


class CaseGap(unittest.TestCase):
    @known("FLAG-40206")
    def test_extent(self):
        ad = frontend('courts.adapter')
        for left, right in [('Acórdão', 'n.º 318/2023'),
                            ('Acórdão do', 'TC n.º 576/2014'),
                            ('Ac.', 'n.º 509/2002'),
                            ('Acórdão do', 'Tribunal Constitucional nº 98/2004'),
                            ('Acórdão', '(com o n.º 206/2026'),
                            ('processo', '701/2025')]:
            for gap in (' ', '\n\n'):
                with self.subTest(left=left, right=right, gap=gap):
                    lead = 'X. ' * 80 + '\nFundamentação\nVeja-se o '
                    token = left + gap + right
                    close = ")" if right.startswith("(") else ""
                    data = (lead + token + close + ', acima.\n\nConclusão.').encode()
                    out = {}
                    meta = dict(decision_id='test', retrieved_at='2024-01-01T00:00:00Z')
                    ad.emit(out, 'pt-tc', meta, 'test.txt', data, ad.ident.Minter(), 'fixture')
                    extent = (len(lead.encode()), len((lead + token).encode()))
                    self.assertIn(extent, [tuple(r['span'][1:]) for r in out.get('reference', [])])
