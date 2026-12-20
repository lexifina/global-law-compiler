"""FLAG-10256 and FLAG-10258: keep the frozen-input check; reconcile the staging pins."""
import json
import os
from pathlib import Path
import unittest


class TestManifestPins(unittest.TestCase):
    def test_landing_units(self):
        store = Path(os.environ.get("GLC_TEST_STORE", "/data/lint/ast-store"))
        tested = 0
        for shard in ("s212", "s227", "s270", "s299"):
            with self.subTest(shard=shard):
                folder = store / "glc-f-land-prov/gen2" / shard
                for d in [*reversed(folder.parents), folder]:
                    if d.is_symlink() or (d / "SEALED.md").exists():
                        self.skipTest("restricted")
                stats = folder / "stats.jsonl"
                if stats.is_symlink() or not stats.is_file():
                    self.skipTest("generation stats unavailable")
                rows = [json.loads(line) for line in stats.read_bytes().splitlines()]
                tested += 1
                self.assertTrue(rows)
                failed = [r["id"] for r in rows if any(
                    "manifest changed since UNITS.json" in e or "FileNotFoundError" in e
                    for e in r.get("errors") or []
                )]
                self.assertEqual(len(failed), 0, failed[:2])
        if not tested:
            self.skipTest("no generation stats")
