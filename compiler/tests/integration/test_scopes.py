"""Distinguish pairs exposed by two checks from two exposed pairs."""
import unittest

if __package__:
    from .partitions import conflicts, audit_candidates, pair_scopes
else:
    from partitions import conflicts, audit_candidates, pair_scopes


class ScopedPairs(unittest.TestCase):
    def test_within_work_only(self):
        rows = [('p', 'e', 'work', i) for i in (0, 1)]
        self.assertFalse(list(conflicts(rows)))
        slots = [('work', 'a', ('p', 'e'), 0), ('work', 'b', ('p', 'e'), 1)]
        self.assertEqual(audit_candidates(slots)[0]['joined'], 1)
        self.assertEqual(pair_scopes([], [(p, e) for p, e, *_ in rows]),
                         dict(across=0, within=1, both=0, union=1))

    def test_sets_not_witnesses(self):
        a, b, c = ('x', 'e'), ('x', 'f'), ('y', 'e')
        self.assertEqual(pair_scopes(iter([a, b, a]), iter([b, c, c])),
                         dict(across=2, within=2, both=1, union=3))

    def test_exclude_provision_only(self):
        with self.assertRaises(ValueError):
            pair_scopes([('p', None)], [])
