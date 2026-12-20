"""Independent XML projection checks, with synthetic controls."""
import unittest
from .projection import projection, interval


class TestProjection(unittest.TestCase):
    def test_exact(self):
        raw = "<d>é\n<a> A&amp;B<i>x</i>!</a></d>".encode()
        flat, elements = projection(raw)
        self.assertEqual(flat, "éA&Bx!")
        self.assertIn(("a", 1, 6), elements)
        text = "é\n A&Bx!".encode()
        self.assertEqual(interval(text, 4, len(text)), (1, 6))
        self.assertNotIn(("a", *interval(text, 4, len(text)-1)), elements)
        with self.assertRaises(UnicodeDecodeError):
            interval(text, 1, 2)

    def test_equal_phrases_at_distinct_addresses(self):
        flat, elements = projection(b"<d><num>1</num><h>1</h></d>")
        self.assertEqual(flat, "11")
        self.assertNotIn(("num", 1, 2), elements)
