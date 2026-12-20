"""Independent paths from stored links, not paths supplied by a producer."""
import unittest

from frontends.common.occurrence_probe import check_tree


def fake(tree, path):
    return tree + ':' + '.'.join(map(str, path))


def row(key, parent, ordinal):
    return dict(tree_id='t', node_key=key, parent_key=parent, ord=ordinal)


class Probe(unittest.TestCase):
    def setUp(self):
        self.rows = [row('t:2.1', 't:2', 1), row('t:', None, 1),
                     row('t:2', 't:', 2), row('t:1', 't:', 1)]

    def test_reverse_one_pass(self):
        self.assertEqual(check_tree('t', 't:', iter(self.rows), fake), 4)

    def test_root_prefix_even_if_repeatable(self):
        for _ in range(2):
            with self.assertRaisesRegex(ValueError, 'occurrence'):
                check_tree('t', 't:1', [row('t:1', None, 1)], fake)

    def test_bad_descendant(self):
        self.rows[0]['node_key'] = 't:1.2.1'
        with self.assertRaisesRegex(ValueError, 'occurrence'):
            check_tree('t', 't:', self.rows, fake)

    def test_empty_wrong_root_and_multiple_roots(self):
        for root, rows in [('t:', []), ('t:2', self.rows),
                           ('t:', self.rows + [row('x', None, 1)])]:
            with self.subTest(root=root), self.assertRaises(ValueError):
                check_tree('t', root, rows, fake)

    def test_detached_cycle(self):
        with self.assertRaises(ValueError):
            check_tree('t', 't:', self.rows + [row('x', 'y', 1), row('y', 'x', 1)], fake)

    def test_malformed_or_duplicate(self):
        for r in [self.rows[1], row('q', 'absent', 1), row('q', 't:', 1),
                  dict(self.rows[0], tree_id='u'), {}, row('', 't:', 3)]:
            with self.subTest(r=r), self.assertRaises(ValueError):
                check_tree('t', 't:', self.rows + [r], fake)

    def test_ordinals(self):
        for ordinal in (True, 0, -1, '1', 1.0, None, 2):
            with self.subTest(o=ordinal), self.assertRaises(ValueError):
                check_tree('t', 't:', [row('t:', None, ordinal)], fake)

    def test_deep_iterative(self):
        rows = [row(str(i), str(i - 1) if i else None, 1) for i in range(1300)]
        self.assertEqual(check_tree('t', '0', rows, lambda t, p: str(len(p))), 1300)
