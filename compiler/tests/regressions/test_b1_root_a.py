"""A rerun must actually expose the same root, not just the same pool of nodes."""
import unittest
from importlib.util import find_spec


@unittest.skipUnless(find_spec("glcv") and find_spec("glcv.baseline") and
                     find_spec("compiler.ids"), "requires B1 and the identity pin")
class RootLink(unittest.TestCase):
    def test_rerun_root_binding(self):
        from copy import deepcopy
        from glcv import baseline as b
        from compiler.ids import keys
        from fixtures.synth import build

        data = build()
        ix = b.C.Index(data)
        mapping = {n["node_key"]: keys.node_key(n["tree_id"], ix.ord_path(n)[1:])
                   for n in data.rows("node")}
        for n in data.rows("node"):
            n["node_key"] = mapping[n["node_key"]]
            n["parent_key"] = mapping.get(n["parent_key"])
        for t in data.rows("tree"):
            t["root_key"] = mapping.get(t.get("root_key"))
        tree, other = data.rows("tree")[:2]
        self.assertTrue(other["root_key"] and tree["root_key"] != other["root_key"])
        ix = b.C.Index(data)
        again = deepcopy(data)

        def faults():
            check = b._keys(keys, {"s": b.C.Index(again)})
            return check(ix, tree, ix.by_key[tree["root_key"]], {"shard": "s"})

        self.assertFalse(faults())
        again.rows("tree")[0]["root_key"] = other["root_key"]
        self.assertTrue(faults(), "second build points to another tree")
