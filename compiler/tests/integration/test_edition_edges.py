"""Foreign legacy addresses must come with a unique edition witness."""
import unittest

if __package__:
    from .edition_edges import EditionIndex
else:
    from edition_edges import EditionIndex


class Address(unittest.TestCase):
    def setUp(self):
        self.index = x = EditionIndex()
        for tree, place, path in [('here', 'AA', 'aa/here.json'),
                                  ('old', 'AA', 'aa/old.json'),
                                  ('new', 'AA', 'aa/new.json'),
                                  ('foreign', 'BB', 'bb/new.json')]:
            x.edition(tree, place, path)
            x.record(tree, '1')
        x.record('new', '2')

    def test_exact_or_local_only(self):
        f = self.index.resolve
        self.assertEqual(f('here', '1'), ('here', '1'))
        self.assertEqual(f('here', '1', cross_file='new'), ('new', '1'))
        self.assertEqual(f('here', '1', target_file='aa/old.json'), ('old', '1'))
        self.assertIsNone(f('here', '2'))
        self.assertIsNone(f('here', '2', cross_file='old'))
        self.assertIsNone(f('here', '2', target_file='aa/gone.json'))

    def test_malformed_scope_never_means_local(self):
        for value in (True, False, '', '../new', 'bb/new.json', 'new.json'):
            self.assertIsNone(self.index.resolve('here', '1', cross_file=value))
        self.assertIsNone(self.index.resolve('here', '1', 'new', 'aa/old.json'))
        self.assertIsNone(self.index.resolve('gone', '1', target_file='aa/new.json'))
        self.assertIsNone(self.index.resolve('here', '1', target_file='bb/new.json'))

    def test_distinct_file_and_stem_cardinalities(self):
        self.index.edition('draft', 'AA', 'aa/draft/new.json')
        self.assertIsNone(self.index.resolve('here', '2', cross_file='new'))
        self.assertEqual(self.index.resolve('here', '2', target_file='aa/new.json'), ('new', '2'))
        self.index.edition('copy', 'AA', 'aa/new.json')
        self.assertIsNone(self.index.resolve('here', '2', target_file='aa/new.json'))

    def test_repeated_and_non_legacy_targets(self):
        for alias in ['2', 'n:example', '']:
            self.index.record('new', alias)
            self.assertIsNone(self.index.resolve('here', alias, cross_file='new'))
