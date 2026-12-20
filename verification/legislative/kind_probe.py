"""Synthetic identity/1 controls for the shared reader; no store or verdict.

Use compiler/tests and the pinned core's parent of compiler/ on the import
path. Run KindControls alone for readers that predate baseline. Every
control uses the real reader; nothing here sets an acceptance threshold.
"""
from hashlib import sha256
import unittest

from compiler.ids import keys as I
from glcv import checks as C
from glcv.bundle import Bundle


class KindControls(unittest.TestCase):
    def test_same_bytes_different_kinds(self):
        ix = indexed('provision')
        root, a, b = ix.nodes
        self.assertEqual([ix.own_words(n) for n in (root, a, b)], ['', 'X\n', 'X\n'])
        self.assertEqual(a['content_key'], b['content_key'])
        self.assertNotEqual(a['subtree_key'], b['subtree_key'])
        self.assertNotEqual(a['node_key'], b['node_key'])
        result = C.c04_keys_consistent(ix)
        self.assertEqual((result['ok'], result['num'], result['den']), (True, 4, 4), result)

    def test_same_bytes_same_kind(self):
        ix = indexed('heading')
        _, a, b = ix.nodes
        self.assertEqual(a['subtree_key'], b['subtree_key'])
        self.assertNotEqual(a['node_key'], b['node_key'])
        result = C.c04_keys_consistent(ix)
        self.assertEqual((result['ok'], result['num'], result['den']), (True, 4, 4), result)

    def check_fault(self, fault, label):
        ix = indexed('provision', fault)
        result = C.c04_keys_consistent(ix)
        self.assertEqual(result['den'], 4)
        self.assertFalse(result['ok'], result)
        self.assertIn((ix.nodes[2]['node_key'], label), result['examples'], result)

    def test_heading_digest_copied_to_provision(self):
        # Even the parent has been rehashed to agree with the invalid leaf.
        self.check_fault('copy', 'subtree_key recompute')

    def test_wrong_words_with_unchanged_subtree(self):
        self.check_fault('words', 'content_key recompute')


class PathControls(unittest.TestCase):
    def test_unique_wrong_path_repeated_in_both_builds(self):
        from glcv import baseline as B
        for fault in (None, 'path'):
            with self.subTest(fault=fault):
                ix, again = (indexed('provision', fault) for _ in range(2))
                t = ix.b.rows('tree')[0]
                reasons = B._keys(I, {'s': again})(ix, t, ix.nodes[0], {'shard': 's'})
                if fault:
                    self.assertTrue(any(ix.nodes[2]['node_key'] in s and 'contract' in s
                                        for s in reasons), reasons)
                else:
                    self.assertEqual(reasons, [])


def indexed(second, fault=None):
    raw = b'X\nX\n'
    h = sha256(raw).hexdigest()
    spec = {f: sha256(f.encode()).hexdigest() for f in I.BUILD_SPEC_FIELDS}
    work, expr = 'w:zz/pair', 'e:zz/pair'
    rendition = I.rendition_key(expr, 'plain_text', [(h, 'as_received@1')])
    tid = I.tree_key(work, expr, rendition, spec)
    rk = I.node_key(tid, [])
    tree = dict(work=work, rendition=rendition, build_spec=dict(expression=expr, digests=spec),
                tree_id=tid, root_key=rk)
    leaves = []
    for i, kind in enumerate(('heading', second), 1):
        lo, hi = 2 * (i - 1), 2 * i
        ck = I.content_key(raw[lo:hi].decode())
        leaves.append(dict(kind=kind, tree_id=tid, parent_key=rk, ord=i, node_key=I.node_key(tid, [i]),
                           content_key=ck, subtree_key=I.subtree_key(ck, kind, []),
                           segments=[dict(text=h, start=lo, end=hi)]))
    if fault == 'copy':
        leaves[1]['subtree_key'] = leaves[0]['subtree_key']
    elif fault == 'words':
        leaves[1]['content_key'] = I.content_key('Y')
    elif fault == 'path':
        leaves[1]['node_key'] = I.node_key(tid, [3])
    children = [(n['kind'], n['subtree_key']) for n in leaves]
    empty = I.content_key('')
    root = dict(kind='instrument', tree_id=tid, ord=1, node_key=rk, content_key=empty,
                subtree_key=I.subtree_key(empty, 'instrument', children),
                segments=[dict(text=h, start=0, end=len(raw))])
    text = dict(text_sha256=h, source_sha256=h, method='as_received')
    tables = dict(tree=[tree], text=[text], node=[root, *leaves])
    return C.Index(Bundle({'key_spec': 'identity/1'}, tables, {h: raw}))


if __name__ == '__main__':
    unittest.main()
