"""Candidate observations only. No inference that a marker is a provision."""
from unittest import TestCase
from sequence import pairs


class Sequences(TestCase):
    def test_bytes(self):
        raw = '  .192 ألف\r\n\nالقرار\n.193باء\n.194 ت'.encode()
        a = raw.index(b'.193')
        b = raw.index(b'.194')
        self.assertEqual(pairs(raw), [(2, a, 192, 1), (a, b, 193, 0)])

    def test_families(self):
        for first, second in [('1.', '2.'), ('1-', '2 -'), ('( 1 )', '(2)'), ('.1', '.2')]:
            raw = (first + ' A\n\t' + second + ' B').encode()
            self.assertEqual(pairs(raw), [(0, len(first) + 4, 1, 0)])

    def test_counters_are_local(self):
        for text in ['1. A\n2- B', '1. A\n2.3b', 'A 1. A\n2. B',
                     '.1 X\n.5 Y\n.2 X', '1- A\n2- 10', '1. X\n2.B',
                     '.7X\n.8', '.1 X\n.2Y\n.3Z']:
            with self.subTest(text=text):
                expected = [(0, 5, 1, 0), (5, 9, 2, 0)] if text.endswith('Z') else []
                self.assertEqual(pairs(text.encode()), expected)

    def test_interleaved_not_a_single_series(self):
        self.assertEqual(pairs(b'.1 X\n1. K\n.2 Y\n2. L'), [(0, 10, 1, 1), (5, 15, 1, 1)])

    def test_undecodable_or_unsupported(self):
        for raw in (b'\xff', b'1. A\r2. B'):
            with self.assertRaises(ValueError):
                pairs(raw)
