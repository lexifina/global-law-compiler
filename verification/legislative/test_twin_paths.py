"""An alias list cannot represent two separate readings in the source order."""
import unittest

from positions import observe
from test_positions import fixture


class Twins(unittest.TestCase):
    def test_deduplicated_storage_not_deduplicated_reading(self):
        inv, rows, stores = fixture()
        shard = stores['held']
        self.assertEqual(len(shard.blobs), 1)
        self.assertEqual(len(shard.rows('acquisition')), 2)
        members = observe(inv, rows, stores)['u/a'].members
        self.assertEqual([m.duplicate_index for m in members], [0, 1])
        self.assertNotEqual(members[0].nodes, members[1].nodes)

    def test_two_acquisitions_one_path_alias(self):
        for collapse_root in (False, True):
            with self.subTest(collapse_root=collapse_root):
                inv, rows, stores = fixture()
                held = stores['held']
                nodes = held.rows('node')
                alias = nodes.pop()['ext']['file']
                nodes[1]['ext']['twins'] = [alias]
                if collapse_root:
                    nodes[0]['segments'].pop()
                    nodes[0]['ext']['members'].pop()
                self.assertEqual(len(held.rows('acquisition')), 2)
                self.assertEqual(rows[0]['source_sha256'], rows[1]['source_sha256'])
                paths = [nodes[1]['ext']['file'], *nodes[1]['ext']['twins']]
                self.assertEqual(paths, [r['file'] for r in rows[:2]])
                with self.assertRaises(ValueError):
                    observe(inv, rows, stores)
