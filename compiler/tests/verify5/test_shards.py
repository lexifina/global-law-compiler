import unittest

from .shards import shadows


class AcrossShards(unittest.TestCase):
    def test_repeated_keys_even_when_tree_is_different(self):
        groups = [('a', ['t:1'], ['n:a', 'n:b']), ('b', ['t:2'], ['n:b'])]
        self.assertEqual(list(shadows(groups)), [('node', 'n:b', 'a', 'b')])

    def test_empty_shard_does_not_reset_index(self):
        groups = [('a', ['t:1'], []), ('b', [], []), ('c', ['t:1'], ['n:c'])]
        self.assertEqual(list(shadows(groups)), [('tree', 't:1', 'a', 'c')])

    def test_separate_generations(self):
        groups = [('a', ['t:1'], ['n:a']), ('b', [], [])]
        for _ in range(2):
            self.assertEqual(list(shadows(iter(groups))), [])
