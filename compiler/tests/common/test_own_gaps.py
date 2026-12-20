import unittest
from frontends.common.own_gaps import own_gaps


class OwnGapsTest(unittest.TestCase):
    def test_empty_children_do_not_split_words(self):
        self.assertEqual(own_gaps(b'word', ('t', 0, 4), [('t', 2, 2)]), [('t', 0, 4)])

    def test_exclude_unsorted_adjacent(self):
        children = (('t', a, b) for a, b in [(4, 5), (2, 4)])
        self.assertEqual(own_gaps(b'1234567', ('t', 1, 6), children),
                         [('t', 1, 2), ('t', 5, 6)])

    def test_nothing_left(self):
        extent = ('t', 0, 1)
        self.assertEqual(own_gaps(b'a', extent, [extent]), [])
        self.assertEqual(own_gaps(b'', ('t', 0, 0), []), [])

    def test_overlapping_siblings(self):
        for second in [(1, 3), (2, 4), (2, 3)]:
            with self.subTest(second=second), self.assertRaises(ValueError):
                own_gaps(b'1234', ('t', 0, 4), [('t', 1, 3), ('t', *second)])

    def test_bad_children(self):
        for child in [('u', 1, 2), ('t', 0, 1), ('t', 1, 4), ('t', 2, 1),
                      ('t', True, 2), ('t', 1., 2), ('t', 1), ('t', 1, 2, 3), 't12']:
            with self.subTest(child=child), self.assertRaises(ValueError):
                own_gaps(b'1234', ('t', 1, 3), [child])

    def test_byte_offsets(self):
        data = 'αβγ'.encode()
        self.assertEqual(own_gaps(data, ['t', 0, 6], [['t', 2, 4]]),
                         [('t', 0, 2), ('t', 4, 6)])
        for bad in [('t', 1, 6), ('t', 2, 3), ('t', 3, 3), ('t', -1, 0),
                    ('t', 0, 7), ('', 0, 6), (None, 0, 6)]:
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    own_gaps(data, bad, [])
                with self.assertRaises(ValueError):
                    own_gaps(data, ('t', 0, 6), [bad])
