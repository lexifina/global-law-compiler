"""Two independently bound shards can agree on every word and still miscite."""
import unittest

if __package__:
    from .partitions import conflicts
    from .whole import expression
else:
    from partitions import conflicts
    from whole import expression


class ScopedLookup(unittest.TestCase):
    p = "p:000000001"
    blank = expression("")
    x = expression("repealed")
    y = expression("new text")

    def test_interleaved(self):
        # Do not compare only to the first row in a p group. Two subsequent
        # shards share a pair; repeated observations of one are not new faults.
        rows = [(self.p, self.y, "a", "s1"), (self.p, self.x, "b", "s2"),
                (self.p, self.x, "b", "s2"), (self.p, self.x, "c", "s3")]
        problems = list(conflicts(rows))
        self.assertEqual(problems, list(conflicts(reversed(rows))))
        self.assertEqual([(p, e) for p, e, *_ in problems],
                         [(self.p, None), (self.p, self.x)])
        self.assertEqual(problems[-1][2:], (("b", "s2"), ("c", "s3")))

    def test_language_and_revision_are_not_owners(self):
        self.assertEqual(list(conflicts([(self.p, e, "a", i)
                                         for i, e in enumerate([self.x, self.y, self.x])])), [])

    def test_empty_and_nonempty_are_distinct(self):
        rows = [(self.p, e, w, "s") for w in "ab" for e in (self.x, self.blank)]
        self.assertEqual({e for p, e, *_ in conflicts(rows)}, {None, self.x, self.blank})

    def test_sort_required(self):
        with self.assertRaises(ValueError):
            list(conflicts([(p, self.x, "a", "s1") for p in ("a", "b", "a")]))
