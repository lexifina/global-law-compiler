"""Every court tier against each legislative tier in both directions.

Tier is supplied in the synthetic namespace. No judicial power is inferred.
"""
import unittest

from test_global_direction_matrix import CHECKS, NUMBERS, probe


PAIRS = tuple(
    edge
    for court in ('J1', 'J2', 'J3', 'J4')
    for level in ('L0', 'L1', 'L2', 'L3', 'L4', 'L5')
    for edge in ((court, 'cites provision', level), (level, 'cites decision', court))
)


class Bidirectional(unittest.TestCase):
    def test_all_tiers(self):
        self.assertEqual(48, len(set(PAIRS)))
        for edge in PAIRS:
            for number in NUMBERS:
                for ecli in (False, True):
                    with self.subTest(edge=edge, number=number, ecli=ecli):
                        self.assertFalse(probe(edge, number, ecli, None))
                        for fault, check in CHECKS.items():
                            self.assertIn(check, probe(edge, number, ecli, fault), fault)
