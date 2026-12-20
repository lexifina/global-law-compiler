"""A document date is not a language version identifier; neither are file paths."""
import unittest

if __package__:
    from .projection import screen, compare, owner_conflicts
else:
    from projection import screen, compare, owner_conflicts


class CrossTest(unittest.TestCase):
    def setUp(self):
        self.a = 't:1 wa txt src shape labels contents x1 203 4 2 ra normal url'.split()
        self.b = 't:2 wa mod src shape edits contents x2 280 4 2 rb mod url'.split()

    def test_two_authors(self):
        data = [('a', self.a), ('a', self.a), ('b', self.b)]
        matches = screen(iter(data))
        self.assertEqual(matches[1], {'wa'})
        self.assertEqual(matches[3], {'src'})
        self.assertFalse(matches[0])
        self.assertEqual(compare(self.a, self.b), ['labels', 'text', 'version'])

    def test_shared_marker(self):
        self.b[1], self.b[7] = 'wb', 'x1'
        self.assertEqual(list(owner_conflicts([('a', self.a), ('a', self.b)])),
                         [('a', 'x1', 'wa', 'wb')])
        self.b[7] = '-'
        self.assertEqual(list(owner_conflicts([('a', self.a), ('a', self.b)])), [])

    def test_same_act_and_label_but_expanded_scope(self):
        if __package__:
            from .projection import scope_conflicts
        else:
            from projection import scope_conflicts
        a = ('repo', 'act', 'text', '66', 314227, 340632)
        b = ('import', 'act', 'text', '66', 314227, 387094)
        c = ('other', 'act', 'text', '67', 340632, 387094)
        self.assertEqual(list(scope_conflicts([a, b, c])), [(a, b)])
        self.assertEqual(list(scope_conflicts([b, a])), [(b, a)])
        same = ('import', *a[1:])
        unknown = ('import', '-', *b[2:])
        empty = ('import', 'act', 'text', '66', 314227, 314227)
        blank = ('repo', '-', *a[2:])
        self.assertFalse(list(scope_conflicts([a, same, unknown, blank, empty])))

    def test_legacy_namespace(self):
        if __package__:
            from .whole import Snapshot, expression
        else:
            from whole import Snapshot, expression
        rows = [('p:1', expression('a'), 'a', 'one', '1'),
                ('p:2', expression('b'), 'b', 'two', '1')]
        scoped = [(('one', 'v', '1'), 'p:1'), (('two', 'v', '1'), 'p:2')]
        self.assertFalse(Snapshot(rows, scoped, []).errors)
        self.assertIn('alias', Snapshot(rows, [('1', p) for _, p in scoped], []).errors)
