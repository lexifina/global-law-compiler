"""Owner collisions across projections, even when both word checks pass."""
import unittest

if __package__:
    from .whole import expression
    from .union import check_union
    from .citation_history import replay
else:
    from whole import expression
    from union import check_union
    from citation_history import replay


class EmptyOwnerTest(unittest.TestCase):
    def test_same_acceptable_empty_expression_different_owner(self):
        empty = 'e:7450e9d04c3354ddbdcb45f50cf4ba3afd30f7284b9852342b112b4a65659d3c'
        a = ('p:000e8g4b7', empty, '', 'alpha')
        b = (*a[:2], '\u3000\n', 'beta')
        self.assertEqual(expression(b[2]), empty)
        for first, second in ((a, b), (b, a)):
            self.assertEqual(replay(first, [first, second]), 'multiple')
            self.assertEqual(replay(first, [second]), 'moved')
            self.assertEqual(replay(first, [first, first]), 'exact')
            rows = [(*first, '7'), (*second, '7')]
            self.assertEqual(check_union(rows), {'reused': 1, 'ambiguous pair owner': 1})

    def test_distinguish_content_change_from_duplicate_owner(self):
        a = ('p:1', expression(''), '', 'one')
        b = ('p:1', expression('body'), 'body', 'one')
        self.assertEqual(check_union([(*a, '7'), (*b, '7')]), {})
        self.assertEqual(replay(a, [b]), 'missing')
        self.assertEqual(replay(a, [a, (*a[:2], b[2], 'two')]), 'wrong text')
        self.assertEqual(check_union([(*a, '7'), (*a, '8')]),
                         {'reused': 1, 'ambiguous pair owner': 1})
