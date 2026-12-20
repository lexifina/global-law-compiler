import unittest

from .coverage import ownership_errors


class ByteOwners(unittest.TestCase):
    def check(self, text, intervals, marks=()):
        return ownership_errors({'t': text.encode()},
                                [('t', a, b, k) for a, b, k in intervals], marks)

    def test_outside_and_marks(self):
        owners = [(2, 3, 'p')]
        self.assertFalse(self.check('  a\n', owners))
        self.assertEqual(self.check('z a\n', owners), [('gap', 't', 0, 2)])
        self.assertFalse(self.check('z a\n', owners, [('t', 0, 1)]))
        self.assertTrue(self.check('z a\n', owners, [('other', 0, 1)]))
        self.assertTrue(self.check('z a\ny', owners, [('t', 0, 2)]))
        self.assertTrue(self.check('A', []))
        self.assertFalse(self.check('', []))

    def test_overlap_and_boundary(self):
        self.assertFalse(self.check('ÉA', [(0, 2, 'p'), (2, 3, 'q')]))
        self.assertTrue(self.check('ÉA', [(0, 1, 'p'), (1, 3, 'q')]))
        self.assertTrue(self.check('ÉA', [(0, 4, 'p')]))
        self.assertTrue(self.check('ÉA', [(0, 3, 'p'), (2, 3, 'q')], [('t', 0, 3)]))
        self.assertTrue(self.check('abc', [(0, 3, 'p'), (0, 3, 'p')]))
        self.assertFalse(self.check('abc', [(0, 3, 'p'), (2, 2, 'q')]))

    def test_shared_positions_not_shared_text(self):
        streams = {'a': b'x', 'b': b'y'}
        pieces = [('a', 0, 1, 'first'), ('b', 0, 1, 'second')]
        self.assertFalse(ownership_errors(streams, pieces, []))
        self.assertTrue(ownership_errors(streams, pieces + [('c', 0, 1, 'third')], []))
        self.assertTrue(ownership_errors(streams, [], [('a', 0, 1)]))
