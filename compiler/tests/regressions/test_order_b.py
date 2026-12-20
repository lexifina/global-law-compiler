"""FLAG-20280–2: boundaries inside signatures, dockets and orders."""
from importlib.util import find_spec
from tempfile import TemporaryDirectory
import unittest


if find_spec('compiler.frontends.courts') is None:
    raise unittest.SkipTest('requires courts checkout')

from compiler.frontends.courts import adapter
from compiler.frontends.courts.ident import Minter


class Order(unittest.TestCase):
    def spans(self, court, text):
        out = {}
        row = dict(decision_id='doc', source='snapshot commit ' + 'a' * 40)
        with TemporaryDirectory() as td:
            adapter.emit(out, court, row, court + '/doc.md', text.encode(), Minter(td + '/r'), 'test')
        return [(a, b, n) for n in out['node'] for _, a, b, *_ in n['segments']]

    def test_appendix(self):
        head = 'Overwegingen\n\n' + 'Toets. ' * 50 + '\n\nBeslissing\n\nDeze uitspraak is gedaan door de Raad.\n\n'
        for marker in ('BIJLAGE', '17. BIJLAGE', '282-886. BIJLAGE', 'Artikel 4'):
            with self.subTest(marker=marker):
                rows = self.spans('nl-rvs', head + marker + '\n\nBepaling.')
                sig = [b for a, b, n in rows if n['kind'] == 'signature']
                self.assertTrue(sig)
                self.assertLessEqual(max(sig), len(head))

    def test_wrapped(self):
        text = '1. Výrok.\n\nč. j.\n\n29\nCo   407/99-62.\n\n2. Výrok.'
        for court in ('cz-ns', 'cz-us'):
            with self.subTest(court=court):
                rows = self.spans(court, text)
                labels = [n.get('label_raw') for _, _, n in rows if n['kind'] == 'paragraph']
                self.assertIn('2.', labels)
                self.assertNotIn('29', labels)

    def test_order(self):
        raw = 'Vu la procédure suivante\n\nTexte.\n\nD E C I D E :\nArticle 1er : Rejet.\nArticle 2 : Notification.'
        target = raw.encode().index(b'Article 2')
        rows = self.spans('fr-ce', raw)
        self.assertFalse(any(a < target < b and n['kind'] == 'paragraph' for a, b, n in rows))
        self.assertIn(target, {a for a, _, _ in rows})

    def test_printed_peers(self):
        for court, markers, gap in (
            ('pt-stj', ('i.', 'ii.', 'iii.'), ' '),
            ('pt-sta', ('A -', 'B -', 'C -'), ' '),
            ('pt-tc', ('2)', '3)', '4)'), ' '),
            ('pt-stj', ('AA)', 'BB)', 'CC)'), ' '),
            ('nl-rvs', ('1.1.', '1.2.', '1.3.'), ''),
        ):
            with self.subTest(court=court, markers=markers):
                body = 'Bij besluit.' if court == 'nl-rvs' else 'Texto.'
                text = '\n\n'.join(marker + gap + body for marker in markers)
                rows = self.spans(court, text)
                labels = [n.get('label_raw') for _, _, n in rows]
                self.assertTrue(set(markers).issubset(labels), labels)

    def test_caption(self):
        rows = self.spans('pt-stj', '## Sumário\n\n1. Texto.\n\n2. Texto.')
        self.assertTrue(any(a == 0 and b <= len('## Sumário\n\n'.encode()) and n['kind'] == 'heading' for a, b, n in rows))
