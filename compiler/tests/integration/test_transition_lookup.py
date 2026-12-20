"""A span change is not a citation alias, including punctuation-only changes."""
import unittest

from compiler.ids.keys import pexpr_key

if __package__:
    from .transition_lookup import compare
else:
    from transition_lookup import compare


class TransitionLookup(unittest.TestCase):
    def verify(self, text, label, old, new, expected='missing'):
        p = 'p:sample'
        a, b = pexpr_key(old), pexpr_key(new)
        self.assertEqual(compare(p, a, b, text.encode(), 0, len(text.encode()), label,
                                 ('source', 5)),
                         ('exact', expected, 'exact', 'exact'))

    def test_references_are_not_leading_labels(self):
        for s, label, tail in [('Article 76 of the Act', 'Article 76 o', 'f the Act'),
                               ('§ 1 genannt', '§ 1 g', 'enannt')]:
            self.verify(s, label, tail, s)

    def test_compound_and_suffix(self):
        for s, label, tail in [('Article 35.1. Loi', 'Article 35', '1. Loi'),
                               ('artículo 5-03 y', 'artículo 5', '-03 y'),
                               ('ARTICULO 28°bis: Ley', 'ARTICULO 28°', 'bis: Ley'),
                               ('第35条の２の２第５項', '第35条の２', 'の２第５項')]:
            self.verify(s, label, tail, s)

    def test_punctuation_boundary_needs_review(self):
        self.verify('22.pants . Likums', '22.pants', 'Likums', '. Likums')
        self.verify('ARTÍCULO 4º : Texto', 'ARTÍCULO 4º', 'Texto', ': Texto')
        # A terminal period can close a genuine label before unspaced body text.
        # Retention here is a measured policy, not a judgement about that label.
        self.verify('Madde 1.Belediye', 'Madde 1.', 'Belediye', 'Madde 1.Belediye')

    def test_unchanged_rebuild(self):
        self.verify('第2条施行', '第2条', '施行', '施行', 'exact')
        self.verify('## Title\nBody', None, 'Body', 'Body', 'exact')

    def test_reject_stale_or_unwitnessed_joins(self):
        a = pexpr_key('Body')
        for p, e, f, owner in [('p:1', a, a, None), ('p:1', a, a, ''),
                               ('n:1', a, a, 'w'), ('p:1', '', a, 'w'),
                               ('p:1', a, pexpr_key('Changed'), 'w')]:
            with self.assertRaises(ValueError):
                compare(p, e, f, b'Body', 0, 4, None, owner)
