"""Published shard outcomes must be reconciled before interpreting an empty tree table."""
import unittest

if __package__:
    from .held_outcome import reconcile
else:
    from held_outcome import reconcile


class HeldOutcome(unittest.TestCase):
    held = dict(listed=2000, attempted=2000, emitted=0, held=2000,
                error=0, complete_trees=0, publish=True)

    def test_published_all_held(self):
        self.assertEqual(reconcile(self.held, 0), ())

    def test_not_a_release_check(self):
        self.assertEqual(reconcile(dict(self.held, publish=False), 0), ())

    def test_disjoint(self):
        mixed = dict(self.held, held=2, error=1, emitted=1997, complete_trees=1997)
        self.assertEqual(reconcile(mixed, 1997), ())
        self.assertEqual(reconcile(dict(mixed, error=0), 1997), ('accounting',))
        self.assertEqual(reconcile(mixed, 1996), ('trees',))

    def test_absent_is_not_zero(self):
        no_error = dict(self.held)
        del no_error['error']
        for bad in [no_error, dict(self.held, error=False),
                    dict(self.held, held=2001, error=-1)]:
            self.assertEqual(reconcile(bad, 0), ('counters',))
