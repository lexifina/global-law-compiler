"""Diagnostic only: distinguish a sampled id from the files backing it.

Run with compiler/tests on the search path. These are observations on the
pinned readers, not an alternative decision rule. Member completeness always
requires an external inventory, even if all the reported paths are distinct.
"""
import unittest

from glcv import baseline as B
from glcv.bundle import Bundle
from verify5.members import emitted_members


PIN = 'a' * 40
TREE = dict(id='x', tree_id='t', shard='s')
FILES = [dict(TREE, acquisition=f'a{i}', path=f'p{i}', position=i+1) for i in range(7010)]


class Cardinality(unittest.TestCase):
    def check(self, ids, rows, status, exceptions):
        m = dict(sample=ids, eligible=ids, seed=1, commit=PIN, identity=PIN, harness=PIN)
        result = B.bundle_row(m, rows, {'s': Bundle(dict(commit=PIN), {}, {})}, None)
        self.assertEqual((result['status'], result['exceptions_total']), (status, exceptions))

    def test_one_tree_many_files(self):
        self.check(['x'], FILES, 'fail', 7009)
        self.check(['x'], [TREE], 'pass', 0)
        self.assertEqual(emitted_members(['x'], FILES, []), [('x', FILES)])

    def test_two_ids(self):
        self.check(['x', 'y'], [TREE, dict(TREE, id='y')], 'fail', 1)
        self.check(['x', 'y'], [TREE, dict(TREE, id='y', tree_id=None)], 'fail', 1)
        self.check(['x', 'y'], [TREE], 'fail', 1)

    def test_member_reader_scope(self):
        for change in [dict(path='p0'), dict(acquisition='a0'), dict(tree_id=None)]:
            with self.assertRaises(ValueError):
                emitted_members(['x'], [FILES[0], dict(FILES[1], **change)], [])
        # No independent expected length supplied to this reader.
        short = FILES[:-1]
        self.assertEqual(emitted_members(['x'], short, []), [('x', short)])


if __name__ == '__main__':
    unittest.main()
