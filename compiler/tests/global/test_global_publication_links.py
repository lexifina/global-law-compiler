"""Supplied publication contexts: test quote storage, not consolidation inference."""
import unittest
from test_global_direction_matrix import probe, CHECKS


PUBLICATIONS = ('code consolidé', 'loi modificative seule', 'consolidated statute',
                'amending act only')
NUMBERS = ('3bis', '3ter', '3quater')


class Publication(unittest.TestCase):
    def test_labels(self):
        for form in PUBLICATIONS:
            edge = ('J3', form, 'L2')
            for number in NUMBERS:
                for ecli in (False, True):
                    with self.subTest(form=form, number=number, ecli=ecli):
                        self.assertEqual(set(), probe(edge, number, ecli, None))
                    for fault, check in CHECKS.items():
                        with self.subTest(form=form, number=number, ecli=ecli, fault=fault):
                            self.assertIn(check, probe(edge, number, ecli, fault))
