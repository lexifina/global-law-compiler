"""A page resumed between two interleaved column pages keeps no false owner (mtdsg-xi-a-9 p10)."""
from importlib.util import find_spec
import unittest

if find_spec("compiler.frontends.un_pdf") is None:
    raise unittest.SkipTest("requires un_pdf")
from compiler.frontends.un_pdf import adapter


class Resume(unittest.TestCase):
    def test_sandwich(self):
        rows = [["unparsed", 0, 10, "column_interleave", 1],
                ["provision", 10, 20, ("Article 5", 5, 1, 4, False, 0), 1],
                ["unparsed", 20, 30, "column_interleave", 1]]
        heads = {4: 5}
        out = adapter._resumed_between_columns(rows, heads.get)
        self.assertEqual(out[1][0], "unparsed")
        self.assertEqual(out[1][3], "column_interleave")

    def test_own_heading_kept(self):
        rows = [["unparsed", 0, 10, "column_interleave", 1],
                ["provision", 10, 20, ("Article 5", 5, 1, 4, False, 0), 1],
                ["unparsed", 20, 30, "column_interleave", 1]]
        out = adapter._resumed_between_columns(rows, {4: 10}.get)
        self.assertEqual(out[1][0], "provision")

    def test_one_side_kept(self):
        rows = [["unparsed", 0, 10, "column_interleave", 1],
                ["provision", 10, 20, ("Article 5", 5, 1, 4, False, 0), 1],
                ["provision", 20, 30, ("Article 6", 6, 1, 5, False, 0), 1]]
        out = adapter._resumed_between_columns(rows, {4: 5, 5: 20}.get)
        self.assertEqual(out[1][0], "provision")
