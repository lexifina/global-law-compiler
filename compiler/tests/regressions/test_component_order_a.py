"""FLAG-10236: source offsets are local to a component."""
import pytest
import unittest
from types import SimpleNamespace

try:
    from glcv.checks import c03_ord
except ModuleNotFoundError as exc:
    if exc.name != 'glcv':
        raise
    c03_ord = None


@unittest.skipIf(c03_ord is None, 'requires harness')
class ComponentOrder(unittest.TestCase):
    def ordered(self, *parts):
        siblings = [dict(ord=i, ord_source='file_order', extents=extents)
                    for i, extents in enumerate(parts, 1)]
        ix = SimpleNamespace(children={'parent': siblings}, trees={}, by_key={},
                             extent=lambda node: node['extents'])
        return c03_ord(ix)['ok']

    @pytest.mark.xfail(reason="FLAG-10236", raises=AssertionError, strict=False)
    def test_component_reset(self):
        self.assertTrue(self.ordered([('a', 280, 281)], [('b', 268, 269)]))

    def test_inversion(self):
        self.assertFalse(self.ordered([('a', 280, 281)], [('a', 268, 269)]))

    @pytest.mark.xfail(reason="FLAG-10236", raises=AssertionError, strict=False)
    def test_masked_inversion(self):
        self.assertFalse(self.ordered([('a', 280, 281), ('b', 0, 1)],
                                      [('a', 268, 269), ('b', 10, 11)]))


if __name__ == '__main__':
    unittest.main()
