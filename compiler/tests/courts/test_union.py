"""Union check over per-court registries (FLAG-70336, FLAG-70340): fails closed on bare key reuse."""
import os, tempfile, unittest
from compiler.frontends.courts import ident, union


class Union(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()

    def court(self, name, decisions, retire_first=False):
        os.makedirs(os.path.join(self.d, name))
        m = ident.Minter(os.path.join(self.d, name, "registry.jsonl"))
        pairs = [m.work_expr(x) for x in decisions]
        if retire_first:
            m.reg.retire(pairs[0][0], "z:" + "0" * 64, m.gen)
        return pairs

    def test_one_court_ok(self):
        self.court("a", ["a/1", "a/2"])
        rep = union.union(union.registries_in(self.d))
        self.assertTrue(rep["ok"]); self.assertEqual(rep["reused"], 0)
        self.assertEqual(rep["local"]["a"]["mints"], 4)

    def test_restart_in_second_court_is_reported(self):
        pa = self.court("a", ["a/1"])
        pb = self.court("b", ["b/1"])
        self.assertEqual(pa, pb)          # the per-court chains restart: same bare keys
        rep = union.union(union.registries_in(self.d))
        self.assertFalse(rep["ok"]); self.assertEqual(rep["reused"], 2)
        self.assertEqual(union.main([self.d]), 1)

    def test_tombstone_over_live_key_is_reported(self):
        self.court("a", ["a/1"], retire_first=True)
        self.court("b", ["b/1"])
        rep = union.union(union.registries_in(self.d))
        self.assertEqual(rep["masked"], 1)
        self.assertFalse(rep["ok"])
