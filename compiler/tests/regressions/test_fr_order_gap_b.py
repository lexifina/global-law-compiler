"""Printed order labels are not necessarily consecutive."""
from tlogb_known import known_case
from importlib.util import find_spec
import unittest

_CASES = {
    'test_order': ('frontends/courts', 'FLAG-20245', [
        {'numbers': (1, 2)},
        {'numbers': (1, 3)},
        {'numbers': (1, 2, 2, 4, 5)},
    ]),
}



@unittest.skipUnless(find_spec('compiler.frontends.courts'), 'needs primary')
class FrenchOrderGap(unittest.TestCase):
    def extract(self, text):
        from compiler.frontends.courts.families import family, jx
        return [c['raw'] for c in jx.extract(text, family('fr-ce'))['citations']]

    def test_order(self):
        for numbers in [(1, 2), (1, 3), (1, 2, 2, 4, 5)]:
            with known_case(self, _CASES, numbers=numbers):
                order = ['D E C I D E :', 'Article 1er : La requête est rejetée.']
                order.extend(f'Article {n} : Le surplus est rejeté.' for n in numbers[1:-1])
                order.append(f'Article {numbers[-1]} : La présente décision sera notifiée au ministre.')
                self.assertEqual(self.extract('\n'.join(order)), [])

    def test_body(self):
        self.assertEqual(self.extract('D E C I D E :\nArticle 1er : Selon l’article 3 du code civil.'
                                      '\nArticle 3 : La présente décision sera notifiée au ministre.').count('article 3 du code civil'), 1)

    def test_quotation(self):
        self.assertEqual(len(self.extract('D E C I D E :\n«\nArticle 1er : Objet.\nArticle 3 : Champ.\n»')), 2)
