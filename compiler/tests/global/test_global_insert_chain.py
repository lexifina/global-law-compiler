"""Preserve the full printed address across bidirectional citations."""
import unittest
from test_global_citation_chain import chain, FAULTS


class InsertedChain(unittest.TestCase):
    def test_reused_labels(self):
        # Supply complete paths: this isolates the graph from extraction.
        for label in ('3bis', '3ter', '3quater', '3terdecies', '3quaterdecies',
                      '250 bis A', '250 bis B', '٣ مكرراً', '๓ทวิ', '3quáter'):
            for role in (None, 'individual', 'lead'):
                for ecli in (False, True):
                    for fault, check in [(None, None), *FAULTS.items()]:
                        with self.subTest(label=label, role=role, ecli=ecli, fault=fault):
                            failures = chain(label, role, ecli, fault, alternate_roles=True,
                                             address=label.replace(' ', ''))
                            if fault is None:
                                self.assertEqual([], failures)
                            else:
                                self.assertIn(check, [r['check'] for r in failures])

    def test_short_path_is_not_the_label(self):
        for label, short in [('250 bis A', '250bis'), ('250 bis B', '250bisA'),
                             ('3terdecies', '3ter'), ('3quaterdecies', '3quater'),
                             ('٣ مكرراً', '٣'), ('๓ทวิ', '๓')]:
            for ecli in (False, True):
                with self.subTest(label=label, ecli=ecli):
                    failures = chain(label, None, ecli, address=short)
                    self.assertIn('C05_references', [r['check'] for r in failures])
