"""Confirm draft owner differences without trusting issuer-local counters."""
import unittest

if __package__:
    from .route_owner import project
else:
    from route_owner import project


class Routes(unittest.TestCase):
    def test_routes_scoped_to_shard_and_observed_work(self):
        a = ('p:1', 'e:x', 't:a', 'w:42')
        x = project([('w:42', 's:aa/act/1')], [('t:a', 'w:42')], [a])
        y = project([('w:42', 's:aa/act/2')], [('t:a', 'w:42')], [a])
        self.assertEqual(list(x) + list(y), [('p:1', 'e:x', 's:aa/act/1'),
                                             ('p:1', 'e:x', 's:aa/act/2')])

    def test_do_not_repair_missing_or_ambiguous_bindings_with_a_counter(self):
        a = ('w:42', 's:aa/act/1')
        b = ('t:a', 'w:42')
        row = ('p:1', 'e:x', 't:a', 'w:42')
        for acts, trees in [([], [b]), ([a], []), ([a, a], [b]),
                            ([a], [b, b]), ([a], [('t:a', 'w:1')]),
                            ([('w:42', '')], [b]), ([('w:42', 'n:1')], [b])]:
            with self.subTest(acts=acts, trees=trees), self.assertRaises(ValueError):
                list(project(acts, trees, [row]))
