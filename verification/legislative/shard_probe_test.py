"""Synthetic B1 intake controls. A source-map shard is a declared path, not a basename."""
import unittest

from glcv import baseline as B
from glcv.bundle import Bundle


def intake(rows, layout, sample=('a',), declared=None):
    stores = {k: Bundle({'commit': 'a'*40}, {'tree': [{'tree_id': t} for t in trees]})
              for k, trees in layout.items()}
    man = dict(branch='family', commit='a'*40, harness='b'*40, identity='c'*40,
               eligible=list(sample), sample=list(sample), seed=7,
               store=list(stores) if declared is None else declared)
    return B.bundle_row(man, rows, stores, None)


def binding(shard='sample/s00', tree='t', item='a'):
    return {'id': item, 'shard': shard, 'tree_id': tree}


class ShardIntake(unittest.TestCase):
    def reject(self, rows, layout, **kw):
        got = intake(rows, layout, **kw)
        self.assertEqual(got['status'], 'fail')
        self.assertLess(got['value'], got['den'])
        self.assertTrue(got['exceptions'])

    def test_full_label(self):
        self.assertEqual(intake([binding()], {'sample/s00': ['t']})['status'], 'pass')

    def test_declared_bare_label(self):
        self.assertEqual(intake([binding('s00')], {'s00': ['t']})['status'], 'pass')

    def test_undeclared_bare_label(self):
        self.reject([binding('s00')], {'sample/s00': ['t']})

    def test_two_matching_basenames_no_inference_from_tree_id(self):
        self.reject([binding('s00')], {'sample/s00': ['t'], 'other/s00': ['u']})

    def test_two_matching_basenames_explicit(self):
        layout = {'sample/s00': ['t'], 'other/s00': ['u']}
        self.assertEqual(intake([binding()], layout)['status'], 'pass')

    def test_wrong_parent_despite_matching_leaf(self):
        self.reject([binding('other/s00')], {'sample/s00': ['t'], 'other/s00': ['u']})

    def test_tree_shadow_across_shards(self):
        self.reject([binding()], {'sample/s00': ['t'], 'other/s00': ['t']})

    def test_tree_shadow_in_shard(self):
        self.reject([binding()], {'sample/s00': ['t', 't']})

    def test_missing_tree(self):
        self.reject([binding()], {'sample/s00': []})

    def test_absent_shard(self):
        r = binding()
        del r['shard']
        self.reject([r], {'sample/s00': ['t']})

    def test_wrong_shard_type(self):
        self.reject([binding(['sample/s00'])], {'sample/s00': ['t']})

    def test_repeated_manifest_path(self):
        self.reject([binding()], {'sample/s00': ['t']}, declared=['sample/s00']*2)

    def test_one_to_many(self):
        layout = {'sample/s00': ['t'], 'sample/s01': ['u']}
        rows = [binding(), binding('sample/s01', 'u')]
        self.assertEqual(intake(rows, layout)['status'], 'pass')

    def test_one_to_many_second_misbound(self):
        self.reject([binding(), binding(tree='u')], {'sample/s00': ['t'], 'sample/s01': ['u']})

    def test_nonsampled_map_rows_out_of_scope(self):
        rows = [binding(), binding('missing', 'v', 'b')]
        self.assertEqual(intake(rows, {'sample/s00': ['t']})['status'], 'pass')


if __name__ == '__main__':
    unittest.main()
