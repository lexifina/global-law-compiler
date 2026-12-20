"""Printed years travel with the citation; supplied static dates stay separate."""
import unittest

from test_global_calendars import PAIRS
from test_global_direction_matrix import CHECKS, probe


# These are source strings in the citation context, not a calendar conversion.
LINKS = (
    ('J3', 'cites', 'L0'), ('J3', 'cites', 'L2'),
    ('L2', 'codifies', 'J3'), ('L2', 'incorporates', 'L0'),
    ('L4', 'supersedes', 'L5'), ('L5', 'cites', 'L2'),
)


class CalendarEdges(unittest.TestCase):
    def test_distinct_printed_dates(self):
        for calendar, (publication, commencement) in PAIRS.items():
            for src, relation, dst in LINKS:
                words = f'published {publication}; effective {commencement}; {relation}'
                edge = (src, words, dst)
                for ecli in (False, True):
                    with self.subTest(calendar=calendar, relation=edge, ecli=ecli):
                        # The helper copies this value into the canonical target path.
                        if not dst.startswith('J'):
                            self.assertIn(CHECKS['ref'], probe(edge, '12 ter', ecli, None))
                        self.assertFalse(probe(edge, '12ter', ecli, None))
                        for fault, check in CHECKS.items():
                            self.assertIn(check, probe(edge, '12ter', ecli, fault), fault)
