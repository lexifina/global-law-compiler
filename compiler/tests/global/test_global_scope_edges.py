"""Exercise each level as both speaker and addressee, without inferring effect.

J3 is a supplied judicial witness even for legislative pairs. An article number
is local to an instrument; a citation does not inherit the speaker's level.
"""
import unittest
from test_global_direction_matrix import CHECKS, EDGES, NUMBERS, probe


EXTRA = (
    ('L0', 'cites implementing statute', 'L2'),
    ('L1', 'refers to treaty', 'L0'),
    ('L1', 'refers to state law', 'L4'),
    ('L2', 'supersedes local rule', 'L5'),
    ('L3', 'implements statute', 'L2'),
    ('L4', 'cites federal law', 'L2'),
    ('L5', 'cites state law', 'L4'),
    ('J3', 'cites constitutional clause', 'L1'),
    ('J3', 'cites regulation', 'L3'),
    ('J3', 'cites state law', 'L4'),
    ('J3', 'cites by-law', 'L5'),
)


class ScopeEdges(unittest.TestCase):
    def test_levels(self):
        all_levels = {f'L{i}' for i in range(6)}
        graph = EDGES + EXTRA
        self.assertEqual(all_levels, {t for s, _, t in graph if s == 'J3'})
        self.assertEqual(all_levels, {s for s, _, _ in graph if s != 'J3'})
        for edge in EXTRA:
            for number in NUMBERS:
                for ecli in (False, True):
                    with self.subTest(edge=edge, number=number, ecli=ecli):
                        self.assertFalse(probe(edge, number, ecli, None))
                        for fault, check in CHECKS.items():
                            self.assertIn(check, probe(edge, number, ecli, fault), fault)
