"""Reusing a generation name is not proof of stable node or build identity."""
import unittest
if __package__:
    from .republication import compare_cut, prefix
else:
    from republication import compare_cut, prefix


class TestRepublication(unittest.TestCase):
    def test_changed_build_not_changed_tree(self):
        a = {'commit': 'a' * 40, 'implementation': 'b' * 64}
        b = dict(a, commit='c' * 40)
        x = {'t:1': ('shape', 'label', 'words', 'v', 'w')}
        self.assertEqual(compare_cut(a, b, x, x), {'shared': 1, 'build': 1})
        self.assertEqual(compare_cut(a, dict(a, implementation='f' * 64), x, x),
                         {'shared': 1, 'implementation': 1})

    def test_changed_tree_same_path(self):
        x = ('shape', 'label', 'words', 'v', 'w')
        y = ('shape', 'heading', 'different', 'v', 'w')
        old, new = {'t:1': x, 't:2': x}, {'t:1': y, 't:3': x}
        self.assertEqual(compare_cut({}, {}, old, new),
                         {'unverified': 1, 'removed': 1, 'added': 1, 'shared': 1,
                          'labels': 1, 'content': 1, 'changed': 1})

    def test_journal_boundary(self):
        self.assertEqual(prefix(b'a\n', b'a\nb\n'), 'append')
        self.assertEqual(prefix(b'a\n', b'a\n'), 'same')
        self.assertEqual(prefix(b'a\nb\n', b'a\n'), 'rewind')
        self.assertEqual(prefix(b'a\nb\n', b'a\nc\n'), 'fork')
        self.assertEqual(prefix(b'a', b'ab\n'), 'partial')
