"""Role-marked wide provision: bound work without a clock-dependent threshold."""
import pytest
import unittest
from glcv import checks


class Fanout:
    def __init__(self, n, overlap=False):
        parts = [["t", 2*i, 2*i+1, "between"] for i in range(n)]
        parts[0][3] = "lead_in"
        if overlap:
            parts[1][2] += 1
        self.nodes = [{"node_key": "p", "kind": "provision", "segments": parts}]
        self.children = {"p": [{"segments": [["t", 2*i+1, 2*i+2]]} for i in range(n)]}
        self.calls = 0

    def extent(self, child):
        self.calls += 1
        return child["segments"]


class RoleFanout(unittest.TestCase):
    def test_touching_and_one_byte_overlap(self):
        self.assertTrue(checks.c02_roles(Fanout(64))["ok"])
        self.assertFalse(checks.c02_roles(Fanout(64, True))["ok"])

    @pytest.mark.xfail(reason="FLAG-10247", raises=AssertionError, strict=False)
    def test_child_visits_scale_with_children_not_cross_product(self):
        small, wide = Fanout(64), Fanout(512)
        for ix in (small, wide):
            if not checks.c02_roles(ix)["ok"]:
                pytest.fail('clean control rejected')
        self.assertLessEqual(wide.calls, max(16 * small.calls, 16 * 512))
