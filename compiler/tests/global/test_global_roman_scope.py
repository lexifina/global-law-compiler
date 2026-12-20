"""Roman label recognition must not consume a distinct alphabetic item."""
import hashlib
import unittest

from compiler.frontends.common.label_numbers import (
    ROMAN_FULL, roman_canonical, roman_value, to_roman,
)
from compiler.ids import keys
from test_global_adjacent_quotes import CASES, expected


class RomanScope(unittest.TestCase):
    def test_expression_distinction(self):
        for name, prefix in CASES.items():
            with self.subTest(name=name):
                expressions = set()
                for letter in ('I', 'i', 'ı', 'İ'):
                    text = f'{prefix} (h) ( {letter} ) (i)'
                    data = text.encode()
                    h = hashlib.sha256(data).hexdigest()
                    e = keys.pexpr_key(keys.enacted_text({h: data}, [(h, 0, len(data))]))
                    self.assertEqual(e, expected(text)[1])
                    expressions.add(e)
                self.assertEqual(len(expressions), 4)

    def test_ascii_round_trip(self):
        for n in range(1, 4000):
            for r in (to_roman(n), to_roman(n).lower()):
                self.assertEqual(roman_value(r, ROMAN_FULL), n)
                self.assertTrue(roman_canonical(r))

    @unittest.expectedFailure
    def test_alphabet_before_case_conversion(self):
        self.assertIsNone(roman_value('ı'))

    @unittest.expectedFailure
    def test_mixed_script_not_canonical(self):
        self.assertFalse(roman_canonical('Vı'))

    @unittest.expectedFailure
    def test_doubled_and_tripled_alphabetic_runs(self):
        # In extended lists the siblings themselves repeat the same letter.
        observed = []
        for size in (2, 3):
            seq = [letter * size for letter in 'ğhıij']
            self.assertTrue(roman_canonical(seq[3]))  # ambiguous in isolation
            observed.append((roman_value(seq[2]), roman_canonical(seq[2])))
        self.assertEqual(observed, [(None, False), (None, False)])
