"""FLAG-70240 against stored node tables.

The tracked source blobs under data/bound/{be,ch} are three trees each from the
stored B1 bundles at 693168b. Rebuild and reload tables for a clean clone. The test binds them with the identity core and
compares every bound n with keys.node_key(t, path), where path is rebuilt
independently of the binder: from each node, follow parent_key up to the root
and collect ord. The root has the empty path.
"""
import hashlib
import os
from pathlib import Path
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))


SOURCES = {
    "be": {
        "arrete/autorite-flamande/2007/2007035836/text.md":
            "d29a0092bcb178ac06044b885d2dfea1e36e65351177678d45567fafff4e6c93",
        "arrete/autorite-flamande/2012/2012035528/text.md":
            "d77a8fe464f560f8d1bbac15950df97bb0f05723904e47c278b91a716d2b3d65",
        "arrete/autorite-flamande/2022/2022033156/text.md":
            "5095a347167479ab73a5c314a1bee4a7ff43d4ce2ee5c72e272c165632addca6",
    },
    "ch": {
        "0.101.2/art-101.md":
            "757078fa1019e972d23fa5f4f844aad30e616fe072688b398f3bb8a08d13aa98",
        "0.103.1/art-016.md":
            "850b73be2e776232370f393fc08a90761d7b9380ca93f5ba63be6eeae7ea5021",
        "0.103.1/art-028.md":
            "cec3988fee1556f6641a708d9b8b462dd09dd01aef58d8cd9e43df779358b827",
    },
}


def _paths(nodes):
    by = {n["node_key"]: n for n in nodes}
    out = {}
    for k, n in by.items():
        path = []
        while n["parent_key"] is not None:
            path.append(n["ord"])
            n = by[n["parent_key"]]
        out[k] = (n["node_key"], path[::-1])
    return out


class BoundTable(unittest.TestCase):
    def setUp(self):
        try:
            import compiler.ids as ids
            from compiler.ids import keys, registry  # noqa: F401
            import compiler.frontends.multilang.ids_bind as ids_bind
            from glcv.bundle import Bundle
        except ModuleNotFoundError as exc:
            if not (exc.name or "").startswith(("compiler", "glcv")):
                raise
            self.skipTest("needs identity core, multilingual frontend and glcv")
        self.ids, self.ids_bind, self.Bundle = ids, ids_bind, Bundle

    def check(self, jur):
        base = Path(HERE, "data", "bound", jur)
        if (base / "tables" / "node.jsonl").exists():
            self.check_bundle(self.Bundle.load(base), jur)
        from compiler.frontends.multilang import adapter, corpus
        from compiler.frontends.multilang import idkeys as keys
        out = {}
        for path, digest in SOURCES[jur].items():
            data = (base / "blobs" / digest).read_bytes()
            self.assertEqual(hashlib.sha256(data).hexdigest(), digest)
            adapter.emit(out, jur.upper(), path, data, keys, "p9-b1", corpus.act_of(jur.upper(), path))
        with tempfile.TemporaryDirectory() as d:
            self.Bundle(tables={k: v for k, v in out.items() if not k.startswith("_")},
                        blobs=out["_blobs"]).save(d)
            self.check_bundle(self.Bundle.load(d), jur)

    def check_bundle(self, B, jur):
        self.assertEqual(len(B.rows("tree")), 3)
        self.assertGreater(len(B.rows("node")), 3)
        spec = self.ids_bind.build_spec(os.path.dirname(self.ids_bind.__file__), "ast/1")
        res = self.ids_bind.bind(B.tables, B.blobs.__getitem__, self.ids,
                                 self.ids.registry.Registry(), "p9-b1", spec)
        self.assertFalse(res.errors)
        nodes = B.rows("node")
        self.assertEqual(len(res.tree), len(B.rows("tree")))
        self.assertEqual(set(res.node), {n["node_key"] for n in nodes})
        roots = {t["tree_id"]: t["root_key"] for t in B.rows("tree")}
        byt = {}
        for n in nodes:
            byt.setdefault(n["tree_id"], []).append(n)
        seen = 0
        for tid, rows in sorted(byt.items()):
            t = res.tree[tid]["t"]
            for k, (root, path) in sorted(_paths(rows).items()):
                with self.subTest(jur=jur, node=k):
                    self.assertEqual(root, roots[tid])
                    if k == root:
                        self.assertEqual(path, [])
                    # persisted row: local key from the same path (root [] -> no phantom step)
                    self.assertEqual(k, self.ids.keys.node_key(tid, path))
                    self.assertEqual(res.node[k]["n"], self.ids.keys.node_key(t, path))
                    self.assertNotEqual(res.node[k]["n"], self.ids.keys.node_key(t, [1] + path))
                    seen += 1
        self.assertEqual(seen, len(nodes))

    def test_be(self):
        self.check("be")

    def test_ch(self):
        self.check("ch")
