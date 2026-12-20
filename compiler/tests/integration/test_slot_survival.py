"""Trace a print slot through a *later* transition on the same input."""
import unittest

if __package__:
    from .span_owners import survival
else:
    from span_owners import survival


def row(k, start, label=None):
    return k, label, [('h', start, start + 1)]


class SlotSurvival(unittest.TestCase):
    a = [row('p', 0), row('q', 1)]
    b = [row('p', 2), row('q', 0), row('r', 1)]

    def check(self, c, expected):
        self.assertEqual(list(survival(self.a, self.b, c)), expected)

    def test_not_transitive(self):
        self.check(self.b, [('p', 'q', 'q'), ('q', 'r', 'r')])

    def test_reversal_and_retirement(self):
        self.check(self.a, [('p', 'q', 'p'), ('q', 'r', 'q')])
        self.check([row('s', 0)], [('p', 'q', 's'), ('q', 'r', None)])

    def test_unknown(self):
        for c in ([row('q', 0), row('r', 0)], [row('s', 0), row('s', 1)],
                  [row('q', 0, 'different')], [('q', None, [('x', 0, 1)])]):
            self.check(c, [('p', 'q', None), ('q', 'r', None)])

    def test_ambiguous_before_or_during(self):
        for mid in (self.b + [row('other', 0)], self.b + [row('p', 5)]):
            self.assertEqual(list(survival(iter(self.a), iter(mid), iter(self.b))),
                             [('q', 'r', 'r')])
        self.assertEqual(list(survival(self.a * 2, self.b, self.a)), [])
