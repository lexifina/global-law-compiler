"""Enacted non-blank descendant text beyond a projected hash input."""
import unittest

if __package__:
    from .extent import omitted
else:
    from extent import omitted


class ExtentTest(unittest.TestCase):
    def setUp(self):
        self.source = {'a': b'Law\nOne. Two. Three. note', 'b': b'More'}
        self.rows = [('p', None, 'provision', [('a', 0, 4)]),
                     ('c', 'p', 'paragraph', [('a', 4, 8), ('a', 9, 13)]),
                     ('d', 'c', 'point', [('a', 13, 20)]),
                     ('n', 'p', 'note', [('a', 20, 25)]),
                     ('q', None, 'provision', [('b', 0, 4)])]

    def gaps(self, *intervals):
        return omitted(self.source, self.rows[::-1], 'p', intervals,
                       exclude={'note', 'editorial', 'furniture'})

    def test_first_child_segment_insufficient(self):
        self.assertEqual(self.gaps(('a', 0, 8)), [('c', 'a', 9, 13), ('d', 'a', 13, 20)])
        self.assertEqual(self.gaps(('a', 0, 7), ('a', 7, 8), ('a', 9, 20)), [])

    def test_component_sensitive_and_partial(self):
        self.rows.append(('e', 'd', 'point', [('b', 0, 4)]))
        self.assertEqual(self.gaps(('a', 0, 20), ('b', 1, 3)),
                         [('e', 'b', 0, 1), ('e', 'b', 3, 4)])

    def test_whitespace_not_a_failure(self):
        self.assertEqual(self.gaps(('a', 0, 13), ('a', 14, 20)), [])
