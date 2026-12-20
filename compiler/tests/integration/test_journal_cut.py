"""Two individually valid prefixes do not prove an address is present at a cut."""
import unittest

if __package__:
    from .journal_cut import JournalCut
else:
    from journal_cut import JournalCut


class TestJournalCut(unittest.TestCase):
    def setUp(self):
        self.journal = JournalCut(
            [{'op': 'mint', 'key': 'w', 'seq': 1, 'hash': 'a'},
             {'op': 'mint', 'key': 'x', 'seq': 2, 'hash': 'b'},
             {'op': 'retire', 'key': 'x', 'seq': 3, 'hash': 'c'}],
            [{'decision': 'd', 'work': 'w', 'expression': 'x', 'seq': 1, 'hash': 't'},
             {'decision': 'other', 'work': 'u', 'expression': 'y', 'seq': 2, 'hash': 'r'}])

    def test_later_record_never_repairs_or_invalidates_old_cut(self):
        f = self.journal.check
        self.assertEqual(f((2, 'b'), (1, 't'), 'd', 'w', 'x'), set())
        self.assertEqual(f((1, 'a'), (1, 't'), 'd', 'w', 'x'), {'before mint'})
        self.assertEqual(f((3, 'c'), (1, 't'), 'd', 'w', 'x'), {'retired'})
        self.assertEqual(f((2, 'b'), (1, 't'), 'other', 'u', 'y'),
                         {'before binding', 'no mint'})

    def test_wrong_issuer_or_row(self):
        f = self.journal.check
        self.assertEqual(f((2, 'b'), (1, 'r'), 'd', 'w', 'x'), {'invalid binding head'})
        self.assertEqual(f((2, 'b'), (1, 't'), 'z', 'w', 'x'), {'no binding'})
        self.assertEqual(f((2, 'b'), (1, 't'), 'd', 'x', 'w'), {'wrong binding'})
        self.assertEqual(f((True, 'a'), (1, 't'), 'd', 'w', 'x'), {'invalid registry head'})
