"""Full-root counterpart of the standalone stream and coverage checks."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from compiler.frontends.common import absorb_census
from test_global_adjacent_quotes import CASES


class CensusControls(unittest.TestCase):
    def test_nested_and_flat(self):
        for name, text in CASES.items():
            with self.subTest(name=name), tempfile.TemporaryDirectory() as d:
                self.check_stream(Path(d), text)

    def check_stream(self, path, text):
        first = (text + ".\n").encode()
        raw = first + b"Publique-se."
        sha = hashlib.sha256(raw).hexdigest()
        end, cut = len(raw), len(first)

        def row(tree, key, parent, kind, start, stop):
            return dict(tree_id=tree, node_key=key, parent_key=parent,
                        kind=kind, segments=[[sha, start, stop]])

        a = row("A", "a", None, "instrument", 0, end)
        b = row("B", "b", None, "instrument", 0, end)
        r = row("A", "p", "a", "provision", 0, end)
        s = row("A", "s", "p", "signature", cut, end)
        v = row("B", "v", "b", "provision", 0, cut)
        w = row("B", "w", "b", "signature", cut, end)
        shard = path / "s00"
        (shard / "blobs").mkdir(parents=True)
        (shard / "tables").mkdir()
        blob = shard / "blobs" / sha
        blob.write_bytes(raw)

        def scan(rows, output):
            (shard / "tables/node.jsonl").write_text(
                "".join(json.dumps(i) + "\n" for i in rows))
            return absorb_census.scan(path, "s00", path / output, "fixture",
                                      "test", unit_from="test")

        grouped = [a, r, s, b, v, w]
        result = scan(grouped, "good")
        self.assertEqual(result["trees"], 2)
        self.assertFalse(result["issues"])
        with self.assertRaisesRegex(ValueError, r"tree split|tree_id reopened in shard: A"):
            scan([a, r, b, v, w, s], "split")
        blob.unlink()
        with self.assertRaisesRegex(ValueError, "text mismatch"):
            scan(grouped, "missing")
