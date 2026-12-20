"""Held-source spot audit tests; these are not the release suite."""
import unittest
from spot import inspect_stream, sha

class Spot(unittest.TestCase):
    text = ' héllo '.encode()
    def check(self, parts, original=None, derived=None):
        raw = original if original is not None else self.text
        data = derived if derived is not None else self.text
        return inspect_stream(raw, self.text, sha(self.text), data, sha(data), 'as_received', parts)

    def test_repeated_envelopes_and_padding(self):
        self.assertEqual(self.check([(1, 7), (1, 7), (1, 4), (5, 7)])[0], len(self.text))

    def test_identical_bad_store_copies_not_independent(self):
        with self.assertRaises(ValueError):
            self.check([(0, 8)], original=b'changed')

    def test_derivation(self):
        with self.assertRaises(ValueError):
            self.check([(0, 8)], derived=b'changed!')

    def test_crossing_split_codepoint_and_omission(self):
        for parts in [[(0, 6), (4, 8)], [(0, 8), (1, 3)], [(1, 4)], [(-1, 8)], [], [(1, 9)]]:
            with self.subTest(parts=parts), self.assertRaises(ValueError):
                self.check(parts)

    def test_xml_comparison_is_not_raw_replay(self):
        raw = b'<doc>A&amp;B</doc>'
        def compare(data):
            return inspect_stream(raw, raw, sha(raw), data, sha(data), 'markup_stripped', [(0,len(data))])
        self.assertEqual(compare(b'\nA&B')[1], 'xml-nonspace')
        with self.assertRaises(ValueError):
            compare(b'A+B')
