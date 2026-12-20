"""A space after the hyphen does not erase a qualified letter member."""
import unittest
from tlg_expected import known
from compiler.frontends.courts.families import fam_pt, jx


class PrintedSuffix(unittest.TestCase):
    @known("FLAG-40233")
    def test_member(self):
        for n in ('685º', '78.º'):
            for space in ('', ' '):
                target = 'artigo ' + n + '-' + space + 'B'
                with self.subTest(target=target):
                    text = target + (" do CPC." if n == "685º" else ", da LTC;")
                    hits = jx.extract(text, fam_pt.FAM)['citations']
                    self.assertTrue(any(c['start'] == 0 and c['type'] == 'leg'
                                        and c['raw'] == text[:c['end']]
                                        and c['end'] >= len(target) for c in hits))

    def test_sentence(self):
        text = 'artigo 78.º - A decisão não é definitiva.'
        hits = jx.extract(text, fam_pt.FAM)['citations']
        self.assertEqual(['artigo 78.º'], [c['raw'] for c in hits if c['type'] == 'leg'])
