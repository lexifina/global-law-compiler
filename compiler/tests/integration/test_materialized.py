"""A release reader must not silently bind a text through the last writer."""
import unittest

if __package__:
    from .materialized import origin, check_shape
else:
    from materialized import origin, check_shape


class Materialized(unittest.TestCase):
    def test_equal_bytes_different_owners(self):
        for order in [('first', 'last'), ('last', 'first')]:
            self.assertEqual('ambiguous', origin(order))
            self.assertEqual('bound', origin(order, tree='first'))
            self.assertEqual('absent', origin(order, rendition='other'))
        self.assertEqual('absent', origin(['first'], tree='last'))
        self.assertEqual('conflict', origin(['a', 'b'], 'a', 'b'))
        self.assertEqual('missing', origin([]))
        self.assertEqual('bound', origin(['q', 'q']))

    def test_recomputed_independently(self):
        try:
            from compiler.ids.keys import node_key, subtree_key
        except ModuleNotFoundError:
            self.skipTest('needs identity core')
        t = 't:' + 'a' * 64
        c = 'c:' + 'f' * 64
        root, a, b = (node_key(t, path) for path in ([], [1], [2]))
        p = subtree_key(c, 'point', [])
        q = subtree_key(c, 'note', [], not_read=True)
        r = subtree_key(c, 'provision', [('point', p), ('note', q)])
        # External order is deliberately not child order.
        rows = [(b, root, 2, 'note', c, q, True),
                (root, None, 1, 'provision', c, r, False),
                (a, root, 1, 'point', c, p, False)]
        self.assertEqual([], list(check_shape(t, rows)))
        rows[0] = (b, root, 1, 'note', c, q, False)
        self.assertEqual({'order', 'path', 'subtree'}, {k for k, _ in check_shape(t, rows)})

    def test_unconnected(self):
        self.assertIn(('detached', 'x'), list(check_shape('t', [
            ('x', 'x', 1, 'note', 'c', 'b', False)])))
