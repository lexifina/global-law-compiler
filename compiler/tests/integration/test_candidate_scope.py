from unittest import TestCase

if __package__:
    from .candidate_scope import classify
    from .candidate_replay import path_fold
else:
    from candidate_scope import classify
    from candidate_replay import path_fold


class CandidateScope(TestCase):
    def test_three_rows_two_trees_local_marker_only(self):
        rows = [('f', 'x', 't', True), ('f', 'y', 't', True),
                ('f', 'z', 'u', False)]
        c = classify(rows)
        self.assertEqual(c['local rows'], 2)
        self.assertEqual(c['cross tree'], 1)
        self.assertEqual(c['missing local marker'], 0)
        self.assertEqual(c['cross only unmarked'], 1)
        self.assertEqual(c['pair cross tree'], 0)

    def test_marker_not_proof_of_repetition(self):
        c = classify([('f', 'x', 't', True)])
        self.assertEqual(c['extra local marker'], 1)
        self.assertEqual(c['repeated'], 0)

    def test_local_collision_covered_only_in_part(self):
        c = classify([('f', 'x', 't', True), ('f', 'x', 't', False)])
        self.assertEqual(c['missing local marker'], 1)
        self.assertEqual(c['pair repeated'], 1)
        self.assertEqual(c['pair cross tree'], 0)
        self.assertEqual(c['many e'], 0)

    def test_pair_collisions_are_distinct_not_cartesian(self):
        rows = [(f, e, t, True) for t in 'abc' for e in 'xy' for f in '01']
        c = classify(rows)
        self.assertEqual(c['pair cross tree'], 2)
        self.assertEqual(c['pair repeated'], 2)
        self.assertEqual(c['many e'], 1)
        self.assertEqual(c['fold collision'], 1)
        self.assertEqual(c['rows'], 12)

    def test_unescaped_slash_aliases_even_with_perfect_digest(self):
        d, f = path_fold('l', ['a/b', 'c'])
        e, g = path_fold('l', ['a', 'b/c'])
        self.assertEqual(d, e)
        c = classify([(f, 'x', 't', False), (g, 'y', 'u', False)])
        self.assertEqual(c['fold collision'], 1)
        self.assertEqual(c['cross only unmarked'], 2)
        self.assertEqual(c['local rows'], 0)

    def test_empty_group_is_not_an_address(self):
        with self.assertRaises(ValueError):
            classify([])
