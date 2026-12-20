"""Regression: numeric path, full build and denominator are independent tests."""
import unittest

if __package__:
    from .promotion_frame import bind, overhang, successor
else:
    from promotion_frame import bind, overhang, successor


class Promotion(unittest.TestCase):
    def setUp(self):
        self.note = dict(job='one', gen=5, commit='a'*40, shards=3, trees=26, provisions=0)
        self.row = dict(self.note, store='/test/one/gen5/', shards_landed=3)

    def status(self, **kwargs):
        return bind('/test', 'one', 5, self.note, self.row | kwargs)

    def test_same_totals_different_build(self):
        self.assertEqual(self.status(), 'matched')
        self.assertEqual(self.status(commit='b'*40), 'conflict')
        self.assertEqual(self.status(commit='a'*8), 'prefix')
        self.assertEqual(self.status(commit=None), 'unpinned')

    def test_incoming_same_coordinates(self):
        for k in ['.incoming-gen5', '.retired-gen5', 'gen05', 'gen5/..', 'gen4']:
            self.assertEqual(self.status(store='/test/one/'+k), 'outside')
        self.assertEqual(self.status(gen=4), 'outside')
        self.assertEqual(self.status(job='two'), 'outside')
        self.assertEqual(self.status(store=None), 'outside')

    def test_note_claims_sibling(self):
        self.note.update(promoted='gen4')
        self.assertEqual(self.status(), 'note-conflict')

    def test_history_and_missing_counts(self):
        self.assertEqual(self.status(count_shards=0, trees=0), 'historical')
        self.assertEqual(self.status(superseded='new version'), 'historical')
        self.assertEqual(self.status(trees=None), 'incomplete')
        self.assertEqual(self.status(trees=False), 'incomplete')
        self.assertEqual(self.status(trees=25), 'counter-conflict')
        self.assertEqual(self.status(count_shards=2), 'counter-conflict')

    def test_more_than_two_is_visibility_not_disposal_authority(self):
        self.assertEqual(overhang(['gen2', 'gen10', 'gen4', '.incoming-gen11']), [2])
        self.assertEqual(overhang(['gen2', 'gen2', 'gen7']), [])

    def test_decisions_are_not_zero_sized_generations(self):
        newer = self.note | {'gen': 7}
        self.assertFalse(successor(self.note, newer, complete=False))
        self.assertFalse(successor(self.note, self.note, complete=True))
        self.assertFalse(successor(self.note, newer | {'job':'two'}, complete=True))
        self.assertFalse(successor(self.note, newer | {'trees':25}, complete=True, decisions=True))
        self.assertTrue(successor(self.note, newer, complete=True, decisions=True))
        self.assertFalse(successor(self.note, newer | {'provisions':None}, complete=True))
        self.assertFalse(successor(self.note | {'provisions':1}, newer, complete=True))
        self.assertTrue(successor(self.note, newer, complete=True))
