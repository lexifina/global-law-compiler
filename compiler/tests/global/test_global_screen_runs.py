"""Node stream boundaries must not change ownership or the tree denominator."""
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


def counts(prefix, between):
    # Closing formula has its own child. The same literal in B is its first line.
    first = (prefix + '.\n').encode()
    raw = first + b'Publique-se.'
    sha = hashlib.sha256(raw).hexdigest()
    root = dict(tree_id='A', node_key='a', kind='provision',
                segments=[[sha, 0, len(raw)]])
    child = dict(tree_id='A', node_key='s', kind='signature', parent_key='a',
                 segments=[[sha, len(first), len(raw)]])
    other = dict(tree_id='B', node_key='b', kind='provision',
                 segments=[[sha, len(first), len(raw)]])
    rows = (root, other, child) if between else (root, child, other)
    with tempfile.TemporaryDirectory() as d:
        p = Path(d)
        (p / 'tables').mkdir()
        (p / 'blobs').mkdir()
        (p / 'blobs' / sha).write_bytes(raw)
        (p / 'tables/node.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in rows))
        _, stats = absorb.scan_shard(d)
        return stats['trees'], stats['nodes'], stats['trees_affected_high']


@unittest.skipUnless(absorb, 'requires shared absorption screen')
class StreamBoundaries(unittest.TestCase):
    def test_grouped(self):
        for name, text in CASES.items():
            with self.subTest(name=name):
                self.assertEqual(counts(text, False), (2, 3, 0))

    @known('FLAG-40245')
    def test_reopened_id(self):
        for name, text in CASES.items():
            with self.subTest(name=name):
                try:
                    result = counts(text, True)
                except ValueError as exc:
                    self.assertRegex(str(exc).lower(), 'tree|contigu|interleav')
                else:
                    self.assertEqual(result, (2, 3, 0))
