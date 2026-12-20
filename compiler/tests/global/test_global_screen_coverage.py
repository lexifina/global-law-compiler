"""Distinguish a negative inspection from a non-readable source segment."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from test_global_adjacent_quotes import CASES
from tlg_expected import known

try:
    from compiler.tests.shared import absorb
except ModuleNotFoundError as exc:
    if exc.name not in ('compiler.tests.shared', 'compiler.tests.shared.absorb'):
        raise
    absorb = None


def inspect_segment(text, present):
    raw = text.encode()
    h = hashlib.sha256(raw).hexdigest()
    with tempfile.TemporaryDirectory() as d:
        p = Path(d)
        (p / 'tables').mkdir()
        (p / 'blobs').mkdir()
        if present:
            (p / 'blobs' / h).write_bytes(raw)
        row = dict(tree_id='T', node_key='n', kind='provision',
                   segments=[[h, 0, len(raw)]])
        (p / 'tables/node.jsonl').write_text(json.dumps(row) + '\n')
        return absorb.scan_shard(d)[1]


@unittest.skipUnless(absorb, 'requires shared absorption screen')
class ScreenCoverage(unittest.TestCase):
    def test_readable_negative(self):
        for name, text in CASES.items():
            with self.subTest(name=name):
                stats = inspect_segment(text, True)
                self.assertEqual(stats['trees'], 1)
                self.assertEqual(stats.get('trees_missing_blob', 0), 0)

    @known('FLAG-40244')
    def test_absent_is_not_readable_negative(self):
        for name, text in CASES.items():
            with self.subTest(name=name):
                try:
                    stats = inspect_segment(text, False)
                except FileNotFoundError:
                    continue
                self.assertEqual(stats.get('trees_missing_blob', 0), 1)
