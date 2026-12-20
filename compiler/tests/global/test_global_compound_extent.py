"""Select a printed unit before supplying a path. No universal 'bis' rewrite."""
import unittest
from test_global_citation_chain import chain
from test_global_direction_matrix import EDGES, CHECKS, probe


LABELS = ('77 bis 4', '129 bis 1', '22 Bis 2', '5 bis', '4e')


class Compound(unittest.TestCase):
    def test_whole(self):
        for label in LABELS:
            address = label.replace(' ', '')
            for ecli in (False, True):
                with self.subTest(label=label, ecli=ecli):
                    self.assertFalse(chain(label, 'individual', ecli, alternate_roles=True, address=address))
                    for wrong in (address[:-1], address + '1'):
                        errors = chain(label, 'individual', ecli, alternate_roles=True, address=wrong)
                        self.assertIn('C05_references', [e['check'] for e in errors])

    def test_directed(self):
        # For a supplied range 5 bis 7, check its two endpoints separately.
        # The graph receives compact paths here; test_whole covers printed gaps.
        for edge in EDGES:
            for label in (*LABELS, '5', '7'):
                number = label.replace(' ', '')
                for ecli in (False, True):
                    with self.subTest(edge=edge, label=label, ecli=ecli):
                        self.assertFalse(probe(edge, number, ecli, None))
                        for fault, check in CHECKS.items():
                            self.assertIn(check, probe(edge, number, ecli, fault))
