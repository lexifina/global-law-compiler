"""Nested printed locators as opaque supplied labels, not inferred paths."""
import unittest

from test_global_direction_matrix import CHECKS, probe


class NestedArticles(unittest.TestCase):
    def test_quoted_article(self):
        labels = ('23(3)', '27', '27(1)', '27(2)', '30', '30(2)', '30(3)',
                  '33(2)', '39', '71(1)(d)', '111(1)(d)')
        for court in ('J3', 'J4'):
            for target in ('L0', 'L2'):
                edge = court, 'cites', target
                for ecli in (False, True):
                    for label in labels:
                        with self.subTest(edge=edge, ecli=ecli, label=label):
                            self.assertFalse(probe(edge, label, ecli, None))
                            for fault, check in CHECKS.items():
                                self.assertIn(check, probe(edge, label, ecli, fault), fault)
