"""FLAG-40199/40200/40201: a citation is bounded by the next section start; a typeset blank-line gap inside
one legislation citation does not cut a paragraph; a heading never splits a citation."""
from importlib.util import find_spec
from tempfile import TemporaryDirectory
import unittest

if find_spec('compiler.frontends.courts') is None:
    raise unittest.SkipTest('requires courts checkout')

from compiler.frontends.courts import adapter, families
from compiler.frontends.courts.families import jx
from compiler.frontends.courts.ident import Minter


def emit(court, data):
    out = {}
    row = dict(decision_id='test', retrieved_at='2024-01-01T00:00:00Z')
    with TemporaryDirectory() as td:
        adapter.emit(out, court, row, 'test.txt', data, Minter(td + '/r'), 'test')
    return out


class SectionBound(unittest.TestCase):
    def test_pl_citation_stops_at_section(self):
        for court in ('pl-tk', 'pl-nsa'):
            for token, following in [('art. 39 ust. 3 ustawy o TK z 1997 r.', 'Z tych względów Trybunał orzekł.'),
                                     ('art. 193 Konstytucji', 'p o s t a n a w i a: dalej')]:
                for sep in ('\n', ''):
                    with self.subTest(court=court, token=token, sep=sep):
                        r = jx.extract('X. ' * 48 + token + sep + following, families.family(court))
                        self.assertEqual(len(r['nodes']), 2)
                        self.assertEqual([c['raw'] for c in r['citations']], [token])

    def test_wrapped_owner_extent(self):
        for court, marker, left, right, sep in (
                ('br-tst', 'Ante o exposto, ', 'art. 71, § 1º, da', 'Lei n. 8.666/93', '\n'),
                ('fr-cass', 'Sur le moyen unique de cassation, ', 'articles 1581, 1498,', '1493 et 1494', '\n'),
                ('pt-tc', 'Fundamentação\n', 'artigos 342.º, 350.º,', '1251.º e 1260.º', '\n\n'),
                ('pt-tdc', 'Fundamentação\n', 'art.º65.º da', 'Lei n.º 1/2020', '\n\n'),
                ('hr-vsrh', 'X\n', 'čl. 131. st. 1. toč. 1.', 'KZH', '\n\n')):
            with self.subTest(court=court):
                lead = 'X. ' * 80 + '\n' + marker
                token = left + sep + right
                out = emit(court, (lead + token + '.\nY').encode())
                refs = [tuple(r['span'][1:]) for r in out.get('reference', [])]
                self.assertIn((len(lead.encode()), len((lead + token).encode())), refs)


class GlueGaps(unittest.TestCase):
    def gaps(self, t, left):
        return adapter.glue_gaps(t, [dict(type='leg', start=0, end=len(t))]), len(left)

    def test_kept(self):
        for left, right in (('artigo 78.º-A da', 'Lei n.º 28/82'), ('čl. 393.', 'ZPP'), ('čl. 365. toč. 1.,', '2. i 3. ZKP')):
            with self.subTest(left=left):
                g, p = self.gaps(left + '\n\n' + right, left)
                self.assertEqual(g, {p})

    def test_cut(self):
        # a stop before the gap ends a paragraph unless it is an ordinal dot before a lone act abbreviation
        for left, right in (('artigo 20.º da CRP.', 'O recorrente'), ('čl. 5.', 'Kazneni zakon'),
                            ('čl. 5. ZPP;', 'ZKP')):
            with self.subTest(left=left):
                g, p = self.gaps(left + '\n\n' + right, left)
                self.assertEqual(g, set())

    def test_paragraph_after_citation_still_cuts(self):
        t = 'X. ' * 80 + '\nFundamentação\nViola o artigo 20.º da CRP.\n\nO recorrente alega o contrário.\n'
        secs, cits = adapter.sections(t, families.family('pt-tc'))
        keep, glue = adapter._spans(cits), adapter.glue_gaps(t, cits)
        cut = t.index('\n\nO recorrente')
        self.assertNotIn(cut, glue)
        pieces = [b for k, s, e, *_ in secs if k != 'unparsed' for b in adapter.blocks(t, s, e, keep, glue)]
        self.assertTrue(any(t[a:b].startswith('O recorrente') for a, b in pieces))


if __name__ == '__main__':
    unittest.main()
