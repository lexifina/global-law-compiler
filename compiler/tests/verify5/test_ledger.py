import unittest
from hashlib import sha256

from .ledger import ledger_errors, rank_bytes


class StoreLedger(unittest.TestCase):
    seed = 'demo'
    keys = ['act\ta', 'act\tg', 'act\t章\u2028A']
    source = [{'id': k, 'tree_id': f't:{i}'} for i, k in enumerate(keys)]
    skips = {'act\tc': 'tax profile'}
    trees = [{'tree_id': 't:2'}, {'tree_id': 't:1'}, {'tree_id': 't:0'}]
    sample = b'act\ta\nact\tg\nact\t\xe7\xab\xa0\xe2\x80\xa8A\n'
    ranks = b''.join(sha256(b'demo\0act\t' + k).hexdigest().encode() + b'\tact\t' + k + b'\t' + reason + b'\n'
                     for k, reason in [(b'a', b'sampled'), (b'c', b'tax profile'), (b'g', b'sampled'),
                                       ('章\u2028A'.encode(), b'sampled')])

    def check(self, **kwargs):
        data = dict(sample=self.sample, ranks=self.ranks, rows=self.source, first=self.trees,
                    second=self.trees[::-1], seed=self.seed, verified_skips=self.skips, drawn=self.keys)
        data.update(kwargs)
        return ledger_errors(**data)

    def test_correct(self):
        self.assertEqual(rank_bytes(self.seed, self.keys, self.skips), self.ranks)
        self.assertEqual(self.check(), [])
        self.assertEqual(self.check(rows=self.source[::-1]), [])

    def test_byte_exact(self):
        self.assertIn('sample', self.check(sample=self.sample[:-1]))
        self.assertIn('ranks', self.check(ranks=self.ranks.replace(b'tax profile', b'not held')))
        self.assertIn('ranks', self.check(seed='another'))
        self.assertIn('ranks', self.check(ranks=self.ranks[1:]))
        self.assertIn('ranks', self.check(ranks=self.ranks + self.ranks))

    def test_id_duplicated_even_with_valid_tree_set(self):
        rows = [dict(x) for x in self.source]
        rows[0]['id'] = rows[1]['id']
        self.assertIn('inputs', self.check(rows=rows))

    def test_tree_reuse_in_both_stores(self):
        rows = [dict(x) for x in self.source]
        rows[0]['tree_id'] = rows[1]['tree_id']
        trees = [{'tree_id': x['tree_id']} for x in rows]
        self.assertIn('bijection', self.check(rows=rows, first=trees, second=trees))

    def test_independent_trees(self):
        for which in ('first', 'second'):
            for other in (self.trees[:2], self.trees + [self.trees[0]],
                          self.trees[:2] + [{'tree_id': 't:3'}]):
                self.assertEqual(self.check(**{which: other}), [which])

    def test_illegal_skip(self):
        for bad in ({'act\tc': 'sampled'}, {'act\ta': 'not held'}):
            with self.assertRaises(ValueError):
                rank_bytes(self.seed, self.keys, bad)
