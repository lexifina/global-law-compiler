import unittest
from .binding import root_errors


class RootJoin(unittest.TestCase):
    def test_corruption(self):
        trees = [dict(tree_id=t, root_key=t+'0') for t in 'AB']
        nodes = [dict(tree_id=t, node_key=t+'0', parent_key=None) for t in 'AB']
        def check(a, b):
            return root_errors(trees, a, b, lambda tid, path: tid + str(len(path)))
        self.assertEqual(check(trees, nodes), [])
        swap = [dict(trees[0], root_key='B0'), trees[1]]
        self.assertIn('A', check(swap, nodes))
        self.assertIn('B', check(trees, nodes + [nodes[1]]))
        self.assertIn('A', check(trees, [dict(nodes[0], parent_key='other'), nodes[1]]))
        self.assertIn('A', check(trees, [dict(nodes[0], tree_id='B'), nodes[1]]))
        self.assertIn('A', check([trees[1]], nodes))
        self.assertIn('B', check(trees + [trees[1]], nodes))
