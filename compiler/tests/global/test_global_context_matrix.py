"""Keep printed context outside a citation's span in both directions."""
import unittest

from test_global_adjacent_quotes import CASES
from test_global_direction_matrix import CHECKS, probe


# Context is deliberately separate from the resolved address. A year or
# a neighbouring ordinal is not a substitute for that address.
EXTRA = {
    'code': 'Civil Code art. 3 bis',
    'statute': 'Act 3 s. 1',
    'consolidated': 'Texte consolidé au 1er mai',
    'amending only': 'À l’article 3, remplacer le deuxième alinéa',
    'authentic pair': 'Article premier / Artikel eins',
    'publication': 'published 1 May',
    'commencement': 'effective 1 July',
    'unlabelled opinion sequence': 'I agree.\nI dissent.',
    'reasoning versus order': 'Motifs […]\nDispositif […]',
    'anonymous': 'A. […] v X.',
}


class ContextMatrix(unittest.TestCase):
    def test_context_and_address(self):
        for name, marker in {**CASES, **EXTRA}.items():
            for edge in (('J3', 'cites', 'L0'), ('L2', 'cites', 'J2')):
                for ecli in (False, True):
                    with self.subTest(frame=name, edge=edge, ecli=ecli):
                        args = edge, '12', ecli
                        prefix = marker + ' '
                        self.assertFalse(probe(*args, None, context=prefix))
                        for fault, check in CHECKS.items():
                            self.assertIn(check, probe(*args, fault, context=prefix), fault)
