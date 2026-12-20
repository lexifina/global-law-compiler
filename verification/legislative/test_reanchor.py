from hashlib import sha256
from unittest import TestCase
from reanchor import revisit


class TestRevisit(TestCase):
    def setUp(self):
        self.raw = 'أ. A 1. B'.encode()
        self.case = dict(raw_sha=sha256(self.raw).hexdigest(), old_start=4,
                         old_end=10, digest=sha256(self.raw[4:]).hexdigest(),
                         boundary=6, label='1.', kind='paragraph')
        self.rows = [(4, 5, 'heading', None), (6, 10, 'paragraph', '1.')]

    def test_changed_occurrence(self):
        self.assertEqual(revisit(self.raw, self.rows, **self.case), (6, 10))

    def test_drift(self):
        for key, value in [('digest', 'x'), ('raw_sha', 'x'), ('old_start', 2),
                           ('old_end', 11), ('boundary', 5), ('boundary', 10),
                           ('kind', 'heading'), ('label', '2.')]:
            with self.assertRaises(ValueError, msg=key):
                revisit(self.raw, self.rows, **dict(self.case, **{key: value}))

    def test_overlap_and_print(self):
        for rows in (self.rows * 2, [(4, 7, 'heading', None)] + self.rows[1:],
                     [(6, 10, 'paragraph', '1-')], [(6, 7, 'paragraph', '1.')]):
            with self.assertRaises(ValueError):
                revisit(self.raw, rows, **self.case)
