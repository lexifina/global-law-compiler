"""Separate repeated internal captions from the numbered sentence below."""
from importlib.util import find_spec
import unittest
from tlogb_known import known_case


@unittest.skipUnless(find_spec('compiler.frontends.p6courts'), 'requires P6')
class InnerGrounds(unittest.TestCase):
    def test_successive_grounds(self):
        from compiler.frontends.p6courts.adapter import layout
        captions = ['Sur le deuxième moyen', 'Enoncé du moyen', 'Énoncé du moyen',
                    'Réponse de la Cour', 'Enoncé des moyens']
        lines = ['Examen des moyens', '10. Texte.', *captions,
                 '11. Sur le deuxième moyen, la demande est rejetée.',
                 'Enoncé du moyen reproduit ci-dessous.',
                 'Réponse de la Cour au premier moyen.']
        raw = '\n\n'.join(lines).encode()
        data, _, _, units, groups, _ = layout('fr-cass', raw, 'text/plain')
        kinds = {i: k for _, children in groups for i, k in children}
        self.assertEqual([data[l:r].decode() for l, r, _ in units], lines)
        expected = {self._testMethodName: ('frontends/p6courts', 'FLAG-20274',
                                           [{'caption': s} for s in captions])}
        for i, line in enumerate(lines):
            if line in captions:
                with known_case(self, expected, caption=line):
                    self.assertEqual(kinds[i], 'heading')
            else:
                self.assertEqual(kinds[i], 'paragraph' if i else 'heading')
