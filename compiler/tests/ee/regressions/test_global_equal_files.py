"""Equal bytes need not denote one legal address in a per-provision source."""
import os
import unittest


@unittest.skipUnless(os.environ.get("GLC_IDS"), "set GLC_IDS to the identity checkout")
class EqualFiles(unittest.TestCase):
    def bind(self, paths):
        from compiler.frontends.ee_git import b1
        from compiler.frontends.ee_git.run_bundle import build
        files = [(p, b'# .\n') for p in paths]
        bundle, _ = build(files, 'test')
        out = b1.bind_keys(bundle, b1._ids(os.environ.get("GLC_IDS", os.getcwd())))
        self.assertFalse(out.errors)
        self.assertEqual(len(bundle.rows('tree')), len(files))
        self.assertEqual(len(out.node), 3 * len(files))
        self.assertEqual(len(set(v['p'] for v in out.node.values() if 'p' in v)), len(files))
        self.assertEqual(len(set(v['q'] for v in out.tree.values())), len(files))
        return out

    def check_distinct(self, paths):
        out = self.bind(paths)
        for table, field in ((out.tree, 't'), (out.node, 'n')):
            with self.subTest(field=field):
                self.assertEqual(len({row[field] for row in table.values()}), len(table))

    def test_same_act(self):
        self.check_distinct(['seadused/demo/para-%03d.md' % n for n in (1, 2, 3)])

    def test_different_acts(self):
        self.check_distinct(['seadused/%s/para-001.md' % a for a in ('demo', 'other')])

    def test_member_selection_replays_without_changing_content(self):
        paths = ['ps/para-%03d.md' % n for n in (1, 2, 3)]
        first, second = self.bind(paths), self.bind(paths[::-1])
        self.assertEqual(first.tree, second.tree)
        self.assertEqual(first.node, second.node)
        self.assertEqual(len({r['m'] for r in first.tree.values()}), 1)
        self.assertEqual(len({r['t'] for r in first.tree.values()}), 3)
        for field in ('c', 'e', 'b'):
            self.assertEqual(len({r[field] for r in first.node.values() if 'p' in r}), 1)
