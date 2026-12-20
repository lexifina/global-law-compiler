"""One pair may resolve at several locators and under different work keys."""
from unittest import TestCase

if __package__:
    from .witness_delta import classify
else:
    from witness_delta import classify


class WitnessDelta(TestCase):
    def setUp(self):
        self.a = ['shard', 'work', 'label', 'layer', 25, 41, 'words']
        self.b = ['copy', 'work', 'label', 'layer', 25, 41, 'words']
        self.c = ['other', 'second', 'label', 'other', 25, 41, 'words']

    def test_repartition_and_repeat(self):
        self.assertEqual(classify([self.a], [self.b]), ('exact', 'same'))
        self.assertEqual(classify([self.a], [self.a, self.b]), ('exact', 'multiplicity'))

    def test_one_poisoned_copy(self):
        bad = [*self.a[:-1], 'changed']
        self.assertEqual(classify([self.a], [self.a, bad]), ('wrong text', 'multiplicity'))
        with self.assertRaises(ValueError):
            classify([self.a, bad], [self.a])

    def test_many_owners_versus_new_owner(self):
        self.assertEqual(classify([self.a, self.c], [self.c]), ('narrowed', 'partial'))
        self.assertEqual(classify([self.a], [self.c]), ('moved', 'disjoint'))
        self.assertEqual(classify([self.a], [self.a, self.c]), ('multiple', 'partial'))
        self.assertEqual(classify([self.a, self.c], [self.c, self.b]), ('multiple', 'same'))

    def test_boundary_and_label_drift_are_distinct(self):
        c = [*self.a[:4], 24, 41, 'words']
        self.assertEqual(classify([self.a], [c]), ('exact', 'extent'))
        self.assertEqual(classify([self.a], [[*self.a[:2], None, *c[3:]]]), ('exact', 'label'))

    def test_missing_or_invalid(self):
        self.assertEqual(classify([self.a], []), ('missing', 'missing'))
        for row in ([], ['s', '-', 'l', 'h', 0, 4, 'words'], [*self.a[:4], 5, 2, 'words']):
            with self.assertRaises(ValueError):
                classify([self.a], [row])
