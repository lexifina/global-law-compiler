import unittest

from .members import emitted_members


class Members(unittest.TestCase):
    def setUp(self):
        self.rows = [dict(id='a', path='x', tree_id='t', acquisition='1'),
                     dict(id='a', path='y', tree_id='t', acquisition='2'),
                     dict(id='b', path='z', tree_id=None, acquisition=None)]

    def check(self, held=('b',)):
        return emitted_members(['b', 'a'], self.rows, held)

    def test_distinct_components_and_draw_order(self):
        self.assertEqual(self.check(), [('a', self.rows[:2])])
        self.rows[2].update(tree_id='u', acquisition='3')
        self.assertEqual(self.check(()), [('b', self.rows[2:]), ('a', self.rows[:2])])

    def test_wrong_holds(self):
        for held in ((), ('a',), ('a', 'b')):
            with self.assertRaises(ValueError):
                self.check(held)
        self.rows.pop()
        with self.assertRaises(ValueError):
            self.check()

    def test_mixed_emission(self):
        for tree in (None, 't2'):
            self.rows[1]['tree_id'] = tree
            with self.assertRaises(ValueError):
                self.check()

    def test_repeated_content_needs_distinct_locations(self):
        for k in ('path', 'acquisition'):
            with self.subTest(k=k):
                self.rows[1][k] = self.rows[0][k]
                with self.assertRaises(ValueError):
                    self.check()
                self.rows[1][k] = 'other'

    def test_shared_tree(self):
        self.rows[2].update(tree_id='t', acquisition='3')
        with self.assertRaises(ValueError):
            self.check(())
