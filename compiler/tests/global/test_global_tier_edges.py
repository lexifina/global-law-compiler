"""Rotate the decision endpoint itself, not a tier token inside a quotation."""
import unittest

from compiler.ids import crosswalk, registry
from test_global_direction_matrix import CHECKS, NUMBERS, probe


LABELS = NUMBERS + ('12ter', '12quater', 'πρώτο', 'первый')


def edges():
    for j in range(1, 5):
        for level in range(6):
            court, law = f'J{j}', f'L{level}'
            for src, dst in ((court, law), (law, court)):
                for label in LABELS:
                    for ecli in (True, False):
                        yield (src, 'cites', dst), label, ecli


class TierEdges(unittest.TestCase):
    def test_tier_endpoints(self):
        for edge, label, form in edges():
            with self.subTest(edge=edge, label=label, ecli=form):
                self.assertFalse(probe(edge, label, form, None))
                for fault, check in CHECKS.items():
                    self.assertIn(check, probe(edge, label, form, fault), fault)

    def test_j3_shared_address(self):
        for label in LABELS:
            with self.subTest(label=label):
                reg = registry.Registry()
                cw = crosswalk.Crosswalk(reg)
                targets = []
                value = 'Article ' + label
                for issuer, start, end in [('treaty', '2001-01-01', '2020-12-31'),
                                           ('code', '2020-01-01', '2024-12-31')]:
                    key = reg.mint('provision', 'fixture', 1)
                    targets.append(key)
                    for scheme in ('printed', issuer):
                        cw.add_alias(crosswalk.alias(
                            issuer, scheme, value, key, {'scheme': 'fixture', 'value': value},
                            start, end, shared=True))
                    self.assertEqual(cw.lookup(issuer, value, '2020-06-01')['targets'], [key])
                for day, expected in [('2000-12-31', []), ('2019-12-31', targets[:1]),
                                      ('2020-01-01', targets), ('2020-12-31', targets),
                                      ('2021-01-01', targets[1:]), ('2025-01-01', []),
                                      (None, targets)]:
                    got = cw.lookup('printed', value, day)
                    self.assertEqual(got['targets'], sorted(expected))
                    self.assertEqual(got['outcome'], ('missing', 'resolved', 'ambiguous')[len(expected)])
