import unittest

from reference_scope import disposition


class Scope(unittest.TestCase):
    def test_source_may_be_the_only_target(self):
        self.assertEqual(disposition('a', 'a', {'a': 1}), 'self')

    def test_multiple_editions_are_not_unheld(self):
        self.assertEqual(disposition('a', 'b', {'b': 4}), 'multiple trees')
        self.assertEqual(disposition('a', 'a', {'a': 4}), 'self multiple')

    def test_target_is_not_an_occurrence(self):
        self.assertEqual(disposition('a', None, {None: 3}), 'no target')
        self.assertEqual(disposition('a', 'c', {'a': 3}), 'not visible')
        self.assertEqual(disposition('a', 'c', {'c': 1}), 'one tree')
