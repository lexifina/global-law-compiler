"""Derive canonical links from local containment, not input row order."""
import os
import unittest
from test_global_quote_owner import CASES


class MemberPaths(unittest.TestCase):
    def test_links(self):
        from compiler.frontends.ee_git import b1
        from compiler.ids.keys import node_key
        for name, label in CASES.items():
            with self.subTest(context=name):
                files = [('seadused/demo/para-%03d.md' % i,
                          ('# .\n' + label + '\n').encode()) for i in (1, 2)]
                bundle, _ = b1.RB.build(files, 'test')
                ids = b1.bind_keys(bundle, b1._ids(os.getcwd()))
                self.assertFalse(ids.errors)
                nodes = {v['node_key']: v for v in bundle.rows('node')}
                links = b1.canonical_links(bundle, ids)
                self.assertEqual(len(links), 6)
                self.assertEqual(len({v['n'] for v in links}), 6)
                self.assertEqual({v['node_key'] for v in links}, set(nodes))
                for row in links:
                    u = nodes[row['node_key']]
                    t = ids.tree[u['tree_id']]['t']
                    path = []
                    while u['parent_key']:
                        path.insert(0, u['ord'])
                        u = nodes[u['parent_key']]
                        self.assertLess(len(path), len(nodes))
                    self.assertEqual(row['path'], path)
                    self.assertEqual(row['n'], node_key(t, path))
                    self.assertEqual(row['parent_n'], node_key(t, path[:-1]) if path else None)
