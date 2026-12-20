"""Transfer of French ordinal boundaries: references vs supplied headings."""
import unittest
from tlg_expected import known
import test_global_code_tail as tail
from test_global_direction_matrix import probe, CHECKS


class ContextOrdinal(unittest.TestCase):
    @known("FLAG-40225")
    def test_french_transfer(self):
        for pilot in (False, True):
            scan = tail.Successor().scans(pilot)
            for prefix, token, end in (
                ('à l’', 'article 1 er', ', les mesures'),
                ('à I\'', 'article 1 er', ', sous'),
                ('[ ', 'art. 1 er', ' ]'),
                ('par l’', 'article 1\ner', ' de ladite loi'),
            ):
                with self.subTest(pilot=pilot, prefix=prefix):
                    self.assertTrue(any(a == len(prefix) and b >= len(prefix + token)
                                        for a, b in scan(prefix + token + end)))

    def test_instrument_context(self):
        # A DECIDE cue also occurs in instruments. Supply the source kind.
        for lines in (2, 3, 4):
            edge = ('L0', 'DECIDE' + '\n' * lines + 'Article 1 er renvoie à', 'L2')
            self.assertFalse(probe(edge, '2', False, None))
            for fault, check in CHECKS.items():
                self.assertIn(check, probe(edge, '2', False, fault))
