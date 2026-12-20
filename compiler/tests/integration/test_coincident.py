"""Raw labels are not evidence of equal byte selection."""
import unittest

if __package__:
    from .extent import coincident
else:
    from extent import coincident


class Coordinates(unittest.TestCase):
    def test_splits_are_neutral(self):
        data = '§abc'.encode()
        self.assertTrue(coincident(data, [('x', 0, 5)],
                                   [('x', 0, 2), ('x', 2, 5)]))

    def test_gaps_reorder_overlap_and_repeated_text(self):
        data = b'aa aa'
        for seq in [[('x', 0, 2), ('x', 3, 5)],
                    [('x', 2, 5), ('x', 0, 2)],
                    [('x', 0, 3), ('x', 2, 5)], [('y', 0, 5)]]:
            self.assertFalse(coincident(data, [('x', 0, 5)], seq))
        self.assertFalse(coincident(data, [('x', 0, 2)], [('x', 3, 5)]))

    def test_vacuous_or_invalid_evidence(self):
        data = 'é x'.encode()
        for seq in [[], [('x', 0, 0)], [('x', 2, 3)],
                    [('x', 0, 1), ('x', 1, 4)], [('x', 0, 5)],
                    [('x', 0, 2), ('y', 2, 4)]]:
            self.assertFalse(coincident(data, seq, seq))
