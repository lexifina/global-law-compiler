"""C04 must detect a well-formed occurrence key from a different path."""
from tlogb_known import unchanged
import pytest
from types import SimpleNamespace
import unittest

try:
    from glcv import checks
    from compiler.ids import keys
except ModuleNotFoundError as exc:
    if exc.name not in ('glcv', 'compiler.ids'):
        raise
    raise unittest.SkipTest('needs verifier and identity core') from exc


class LeafPath(unittest.TestCase):
    def check_leaf(self, ordinal):
        tree = keys.hashed_key('tree', ['fixture'])
        content = keys.content_key('')
        sub = keys.subtree_key(content, 'paragraph', ())
        root = dict(tree_id=tree, node_key=keys.node_key(tree, ()), ord=1,
                    kind='document', content_key=content,
                    subtree_key=keys.subtree_key(content, 'document', (('paragraph', sub),)))
        leaf = dict(tree_id=tree, ord=1, node_key=keys.node_key(tree, (ordinal,)),
                    parent_key=root['node_key'], kind='paragraph', content_key=content,
                    subtree_key=sub)
        # Isolate node checks; there is no tree metadata to perturb here.
        ix = SimpleNamespace(b=SimpleNamespace(manifest={'key_spec': 'identity/1'},
                                               rows=lambda name: []),
                             nodes=[root, leaf], children={root['node_key']: [leaf]},
                             own_words=lambda n: '',
                             ord_path=lambda n: [1] if n is root else [1, n['ord']])
        return checks.c04_keys_consistent(ix)['ok']

    def test_actual_path(self):
        self.assertTrue(self.check_leaf(1))

    @pytest.mark.xfail(unchanged('tests/glcv/checks.py'), raises=AssertionError, reason='FLAG-20204 on 75039bed')
    def test_other_path(self):
        self.assertFalse(self.check_leaf(2))
