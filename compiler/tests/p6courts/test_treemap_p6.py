"""FLAG-70276: old -> new tree map between two generations (P6 courts)."""
import gzip, json, os, tempfile, unittest

from compiler.frontends.p6courts import treemap


def shard(root, gen, s, commit, trees, attempts=()):
    d = os.path.join(root, gen, s); os.makedirs(os.path.join(d, "tables"))
    json.dump({"commit": commit}, open(os.path.join(d, "manifest.json"), "w"))
    with open(os.path.join(d, "stats.jsonl"), "w") as f, open(os.path.join(d, "tables", "tree.jsonl"), "w") as g:
        for court, i, tid, nodes, dig in trees:
            f.write(json.dumps(dict(court=court, id=i, tree_id=tid, nodes=nodes)) + "\n")
            g.write(json.dumps(dict(tree_id=tid, rendition="r:" + i, build_spec=dict(expression="x:" + i, digests=dig))) + "\n")
    with open(os.path.join(d, "attempts.jsonl"), "w") as f:
        for court, i, st, failed in attempts:
            f.write(json.dumps(dict(court=court, id=i, status=st, failed=failed)) + "\n")


class TreeMap(unittest.TestCase):
    def test_statuses_and_reasons(self):
        with tempfile.TemporaryDirectory() as root:
            shard(root, "gen2", "s00", "a" * 40, [("fr-cass", "A", "t:1", 7, {"rules": "r1"}), ("fr-cass", "B", "t:2", 5, {"rules": "r1"}),
                                                 ("fr-cass", "C", "t:3", 5, {"rules": "r1"})],
                  [("pl-nsa", "D", "held", ["K01_decision"])])
            shard(root, "gen3", "s00", "b" * 40, [("fr-cass", "A", "t:1", 7, {"rules": "r1"}), ("fr-cass", "B", "t:4", 5, {"rules": "r2"}),
                                                 ("fr-cass", "C", "t:5", 6, {"rules": "r2"}), ("pl-nsa", "D", "t:6", 4, {"rules": "r2"})])
            s = treemap.build(root, "gen2", "gen3")
            self.assertEqual(s["totals"], {"same_tree": 1, "rekeyed_same_shape": 1, "rekeyed_shape_changed": 1, "new_only": 1})
            self.assertEqual(s["count_changes"], {"fr-cass:nodes": 1})
            self.assertEqual(s["one_side"], {"new_only:held:K01_decision": 1})
            self.assertEqual(s["rekey_reasons"], {"expr_same=True,rend_same=True,digests=": 1,
                                                  "expr_same=True,rend_same=True,digests=rules": 2})
            rows = {r["id"]: r for r in map(json.loads, gzip.open(os.path.join(root, "maps", "gen2-gen3.jsonl.gz"), "rt"))}
            self.assertEqual((rows["B"]["old"]["tree_id"], rows["B"]["new"]["tree_id"]), ("t:2", "t:4"))
            self.assertIsNone(rows["D"]["old"])

    def test_held_only_shard_without_tables(self):
        with tempfile.TemporaryDirectory() as root:
            shard(root, "gen2", "s00", "a" * 40, [])
            os.remove(os.path.join(root, "gen2", "s00", "tables", "tree.jsonl"))
            shard(root, "gen3", "s00", "b" * 40, [])
            self.assertEqual(treemap.build(root, "gen2", "gen3")["totals"], {})

    def test_rerun_identical_bytes(self):
        # coach 1609b: the map file carries no timestamp, so a rerun gives identical bytes
        import time
        with tempfile.TemporaryDirectory() as root:
            shard(root, "gen2", "s00", "a" * 40, [("fr-cass", "A", "t:1", 7, {"rules": "r1"})])
            shard(root, "gen3", "s00", "b" * 40, [("fr-cass", "A", "t:2", 7, {"rules": "r2"})])
            p = os.path.join(root, "maps", "gen2-gen3.jsonl.gz")
            s1 = treemap.build(root, "gen2", "gen3"); b1 = open(p, "rb").read()
            time.sleep(1.1)
            s2 = treemap.build(root, "gen2", "gen3"); b2 = open(p, "rb").read()
            self.assertEqual(b1, b2)
            self.assertEqual(s1["sha256"], s2["sha256"])
            self.assertEqual(b1[4:8], bytes(4))  # gzip header mtime field is zero


if __name__ == "__main__":
    unittest.main()
