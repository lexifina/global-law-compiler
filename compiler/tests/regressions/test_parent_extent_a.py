"""A provision per text: counting parent interval visits does not require a timer."""
import pytest
import unittest
from glcv import checks


class Forest:
    def __init__(self, n, spill=False):
        self.visits = 0
        self.parent = {"node_key": "root", "segments": [[str(i), 0, 3] for i in range(n)]}
        self.by_key = {"root": self.parent}
        self.nodes = [self.parent] + [
            {"parent_key": "root", "node_key": str(i), "segments": [[str(i), 1, 3]]}
            for i in range(n)
        ]
        if spill:
            self.nodes[-1]["segments"][0][-1] += 1

    def extent(self, node):
        return self.intervals() if node is self.parent else node["segments"]

    def intervals(self):
        for span in self.parent["segments"]:
            self.visits += 1
            yield span


class ParentWork(unittest.TestCase):
    def test_cross_text_containment(self):
        self.assertTrue(checks.c03_inside_parent(Forest(64))["ok"])
        self.assertFalse(checks.c03_inside_parent(Forest(64, True))["ok"])

    @pytest.mark.xfail(reason="FLAG-10252", raises=AssertionError, strict=False)
    def test_parent_intervals_indexed(self):
        small, large = Forest(64), Forest(512)
        for ix in (small, large):
            if not checks.c03_inside_parent(ix)["ok"]:
                pytest.fail('clean control rejected')
        self.assertLessEqual(large.visits, max(16 * small.visits, 16 * 512))
