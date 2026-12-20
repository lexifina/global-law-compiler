"""Exercise all directed fault controls independently of the printed role vocabulary."""
import unittest
from test_global_citation_chain import FAULTS, chain


class DirectedControls(unittest.TestCase):
    def test_alternate_roles(self):
        # This is not a mapping of individual to majority or of lead to majority.
        # Use accepted tags on the same tree to isolate the other invariants.
        for number in ('12', '٣', '१२', '十二', '๑๒', 'י״ב', '፲፪', '12bis'):
            for multiple in (None, 'individual', 'lead'):
                for ecli in (False, True):
                    for fault, check in [(None, None), *FAULTS.items()]:
                        with self.subTest(number=number, mode=multiple, ecli=ecli, fault=fault):
                            rejected = chain(number, multiple, ecli, fault, alternate_roles=True)
                            if fault is None:
                                self.assertEqual([], rejected)
                            else:
                                self.assertIn(check, [r['check'] for r in rejected])
