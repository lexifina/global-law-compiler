"""Shared bytes need not imply the same work, place of retrieval or edition."""
import unittest

if __package__:
    from .paths import bindings, one_layer, bare_work
else:
    from paths import bindings, one_layer, bare_work


class Paths(unittest.TestCase):
    def test_direct_route_differs_from_collapsed_route(self):
        texts = {'a': {'q1'}, 'b': {'q2'}, 'c': {'q1', 'q2'}}
        self.assertEqual(one_layer('q2', ['a'], texts), 'different')
        self.assertEqual(one_layer(None, ['a'], texts), 'inherited')
        self.assertEqual(one_layer('q1', ['c'], texts), 'multiple')
        self.assertEqual(one_layer('q1', ['a', 'b'], texts), 'compound')
        self.assertEqual(one_layer('q2', ['b'], texts), 'same')
        self.assertEqual(one_layer('q1', ['absent'], texts), 'absent')

    def test_identifier_not_injective_within_court(self):
        ids = {}
        self.assertIsNone(bindings(ids, ('a', 2), 'X'))
        self.assertIsNone(bindings(ids, ('b', 2), 'Y'))
        self.assertIsNone(bindings(ids, ('a', 2), 'X'))
        self.assertEqual(bindings(ids, ('a', 2), 'Y'), 'X')

    def test_namespace_normalization_is_only_a_screen(self):
        self.assertEqual(bare_work('leg:n:ab/123'), bare_work('w:n:ab/123'))
        self.assertNotEqual(bare_work('leg:n:ab/123'), bare_work('leg:l:ab/123'))
        self.assertNotEqual(bare_work('leg:n:ab/123'), bare_work('leg:n:ab/0123'))
