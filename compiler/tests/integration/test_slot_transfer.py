"""A growing producer can mask a newly affected producer."""
import unittest

if __package__:
    from .slot_transfer import changes
else:
    from slot_transfer import changes


class TestSlotTransfer(unittest.TestCase):
    def test_new_court_producer(self):
        old = {'a': (17, 17), 'b': (55, 55), 'c': (0, 0), 'p': (37, 0)}
        new = {'a': (19, 19), 'b': (55, 55), 'c': (2, 2), 'p': (37, 0)}
        self.assertEqual(changes(old, new), {'a': ('continuing', 2), 'c': ('first exposure', 2)})

    def test_new_gap_and_repair_cancel(self):
        old = {'a': (2, 2), 'b': (2, 0)}
        new = {'a': (2, 0), 'b': (2, 2)}
        self.assertEqual(changes(old, new), {'a': ('cleared', -2), 'b': ('new gap', 2)})

    def test_empty_does_not_clear(self):
        self.assertEqual(changes({'a': (2, 2)}, {'a': (0, 0)}), {'a': ('no rows', -2)})

    def test_not_observed_is_not_zero(self):
        with self.assertRaises(ValueError):
            changes({}, {'c': (2, 2)})

    def test_cannot_exceed_rows(self):
        with self.assertRaises(ValueError):
            changes({'x': (1, 2)}, {'x': (2, 2)})
