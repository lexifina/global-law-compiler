"""Do not silently union tables minted by non-overlapping runs of a serial issuer."""
import unittest

if __package__:
    from .whole import expression
    from .union import check_union
else:
    from whole import expression
    from union import check_union


class UnionTest(unittest.TestCase):
    def test_independent_mints(self):
        e = expression('same')
        a = [('p:1', e, 'same', 'work', 'a'), ('p:2', expression('old'), 'old', 'work', 'b')]
        b = [('p:1', e, 'same', 'other', 'a'), ('p:2', e, 'same', 'other', 'b')]
        expected = {'reused': 2, 'ambiguous pair owner': 1}
        self.assertEqual(check_union([*a, *b]), expected)
        self.assertEqual(check_union([*b, *a]), expected)

    def test_same_provision_new_wording(self):
        a = ('p:1', expression('a'), 'a', 'work', 'a')
        b = ('p:1', expression('b'), 'b', 'work', 'a')
        self.assertEqual(check_union([a, b, a]), {})
        self.assertEqual(check_union([a, ('p:2', *b[1:])]), {'two mints': 1})
        self.assertEqual(check_union([a, ('p:1', b[1], *a[2:])]), {'expression': 1})
