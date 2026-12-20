import unittest

if __package__:
    from .legacy_edges import LegacyEdges
else:
    from legacy_edges import LegacyEdges


class EdgeCheck(unittest.TestCase):
    def setUp(self):
        self.idx = LegacyEdges()
        self.idx.bind('AA/ACT/1', 'old', 'n:1')
        self.idx.bind('AA/ACT/1', 'new', 'n:2')
        self.idx.bind('AA/ACT/2', 'new', 'n:3')

    def test_local_first(self):
        self.assertEqual('local', self.idx.resolve('old', 'AA/ACT/1'))
        self.assertEqual('local', self.idx.resolve('new', 'AA/ACT/1'))

    def test_distinguish_global_and_ambiguous(self):
        self.assertEqual('other', self.idx.resolve('x', 'AA/ACT/2'))
        self.assertEqual('ambiguous', self.idx.resolve('x', 'AA/ACT/1'))

    def test_no_guess_or_occurrence_lookup(self):
        self.assertEqual('missing', self.idx.resolve('old', 'AA/ACT/1~2'))
        self.assertEqual('missing', self.idx.resolve('old', None))
        self.assertEqual('occurrence', self.idx.resolve('old', 'n:1'))

    def test_local_ambiguous_when_two_targets(self):
        self.idx.bind('AA/ACT/1', 'old', 'n:4')
        self.assertEqual('local ambiguous', self.idx.resolve('old', 'AA/ACT/1'))
        self.assertEqual('local', self.idx.resolve('new', 'AA/ACT/1'))
