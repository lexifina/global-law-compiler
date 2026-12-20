"""Tests for the shared B1 spot sampler. No reading of published material.

Use compiler/tests on the module search path. No private draw implementation.
The spot list is only an index into the later review of the source bytes.
"""
import random
import unittest
from collections import Counter
from types import SimpleNamespace

from glcv import baseline as B


class Mini:
    def __init__(self, sizes):
        self.trees = {}
        self.tree_nodes = {}
        self.by_key = {}
        self.visits = Counter()
        for t, size in sizes.items():
            self.trees[t] = dict(root_key=t + '/0')
            self.tree_nodes[t] = [dict(node_key=f'{t}/{n}', tree_id=t) for n in range(size)]
            self.by_key.update((row['node_key'], row) for row in self.tree_nodes[t])
        # Looking up the same tree once per acquisition is already too late
        # to bound the work if all of its nodes are then enumerated.
        class Nodes(dict):
            def __getitem__(this, t):
                self.visits[t] += 1
                return super().__getitem__(t)
        self.tree_nodes = Nodes(self.tree_nodes)

    @staticmethod
    def extent(x):
        return [(x['tree_id'], 0, 1)]

    @staticmethod
    def own_words(x):
        return x['node_key']


def draw(stores, bindings, n=30):
    sm = SimpleNamespace(ix=stores)
    sm.items = [(i, [dict(shard=s, tree_id=t) for s, t in rows]) for i, rows in bindings]
    sm.tree = lambda r: B.Sample.tree(sm, r)
    result = B.spot({'seed': 20261216}, sm, n=n)
    return [(r['id'], r['node_key']) for r in result]


class SpotPopulation(unittest.TestCase):
    def setUp(self):
        self.a = Mini({'a': 42, 'b': 3})
        self.s = {'s': self.a}
        self.ra, self.rb = ('s', 'a'), ('s', 'b')
        self.base = [('i1', [self.ra]), ('i2', [self.rb])]

    def test_no_alias_preserves_seeded_order(self):
        pairs = [('i1' if k.startswith('a/') else 'i2', k) for k in self.a.by_key]
        self.assertEqual(draw(self.s, self.base), random.Random(20261216).sample(sorted(pairs), 30))

    def test_repeat_map_rows_are_not_more_nodes(self):
        many = [('i2', [self.rb] * 7010), ('i1', [self.ra])]
        self.assertEqual(draw(self.s, many), draw(self.s, self.base))

    def test_enumerate_tree_once(self):
        draw(self.s, [('i1', [self.ra] * 4), ('i2', [self.rb] * 8)])
        self.assertEqual(self.a.visits, {'a': 1, 'b': 1})

    def test_distinct_input_aliases_have_one_stable_representative(self):
        more = [('i3', [self.rb]), ('i2', [self.rb, self.rb]), ('i1', [self.ra])]
        self.assertEqual(draw(self.s, more, 99), draw(self.s, self.base, 99))
        self.assertEqual(draw(self.s, list(reversed(more)), 99), draw(self.s, self.base, 99))

    def test_distinct_trees_per_input_remain(self):
        rows = draw(self.s, [('i', [self.rb, self.ra, self.rb])], 99)
        self.assertCountEqual(rows, [('i', k) for k in self.a.by_key])

    def test_different_trees_in_different_shards(self):
        stores = dict(self.s, s2=Mini({'c': 5}))
        rows = draw(stores, self.base + [('i3', [('s2', 'c')])], 99)
        self.assertEqual(len(rows), 50)
        self.assertEqual(len(set(rows)), 50)

    def test_duplicate_of_same_tree_in_second_shard_is_not_extra_weight(self):
        stores = dict(self.s, s2=Mini({'b': 3}))
        rows = [('i3', [('s2', 'b')])] + self.base
        self.assertEqual(draw(stores, rows, 99), draw(self.s, self.base, 99))

    def test_dangling_or_unbound_map_row_is_not_a_candidate(self):
        bad = [('i0', [('s', 'absent'), ('absent', 'a')]), ('i00', [])]
        self.assertEqual(draw(self.s, bad + self.base), draw(self.s, self.base))

    def test_short_unique_population_cannot_fill_thirty(self):
        self.assertEqual(len(draw(self.s, [('i2', [self.rb] * 30)])), 3)

    def test_repeated_node_row_does_not_supply_extra_place(self):
        self.a.tree_nodes['b'].append(self.a.by_key['b/1'])
        self.assertEqual(len(draw(self.s, [('i2', [self.rb])])), 3)


if __name__ == '__main__':
    unittest.main()
