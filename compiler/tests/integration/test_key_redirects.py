import unittest

from key_redirects import redirects


class Redirects(unittest.TestCase):
    def test_swap_and_cross_work(self):
        a = ('x', 'a', 'e')
        b = ('y', 'b', 'f')
        c, _ = redirects([(*a, 'p'), (*b, 'q')], [(*a, 'q'), (*b, 'p')])
        self.assertEqual(c['changed'], 2)
        self.assertEqual(c['reciprocal edges'], 2)
        self.assertEqual(c['different work'], 2)
        self.assertEqual(c['different expression'], 2)

    def test_repeated_target_with_hidden_other_work(self):
        a, b, d = ('x', 'a', 'e'), ('y', 'b', 'e'), ('x', 'c', 'e')
        c, cases = redirects([(*a, 'p'), (*b, 'q'), (*d, 'q')], [(*a, 'q')])
        self.assertEqual(c['mixed work'], 1)
        self.assertEqual(c['same expression'], 1)
        self.assertEqual(c['different work'], 0)
        self.assertIn('mixed work', cases)

    def test_same_work_nonreciprocal(self):
        a, b = ('x', 'a', 'e'), ('x', 'b', 'e')
        c, _ = redirects([(*a, 'p'), (*b, 'q'), (*b, 'q')],
                         [(*a, 'q'), (*a, 'q'), (*b, 'r')])
        self.assertEqual(c['changed'], 2)
        self.assertEqual(c['reciprocal edges'], 0)
        self.assertEqual(c['same work'], 1)
        self.assertEqual(c['unseen'], 1)

    def test_no_redirect_from_ambiguous_or_missing(self):
        a, b = ('x', 'a', 'e'), ('x', '-', 'e')
        c, _ = redirects([(*a, 'p'), (*a, 's'), (*b, 'r')],
                         [(*a, 'q'), (*b, 'p')])
        self.assertEqual(c['changed'], 0)
