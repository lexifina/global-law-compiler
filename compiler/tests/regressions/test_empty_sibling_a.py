"""A point marker cannot separate overlapping nonempty siblings."""
import pytest
import unittest
from glcv import checks


class Siblings:
    def __init__(self, *spans):
        self.children = {"parent": [dict(node_key=str(i), span=span)
                                    for i, span in enumerate(spans)]}

    def extent(self, child):
        return [child["span"]]


class EmptySibling(unittest.TestCase):
    @pytest.mark.xfail(reason="FLAG-10251", raises=AssertionError, strict=False)
    def test_point_between_overlaps(self):
        ix = Siblings(("t", 0, 10), ("t", 2, 2), ("t", 3, 4))
        self.assertFalse(checks.c03_sibling_overlap(ix)["ok"])

    def test_touch_and_distinct_texts(self):
        ix = Siblings(("t", 0, 10), ("t", 2, 2), ("t", 10, 12), ("u", 3, 4))
        self.assertTrue(checks.c03_sibling_overlap(ix)["ok"])
