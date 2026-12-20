"""Different time predicates must survive expression assembly, not date inference."""
import hashlib
import unittest

from compiler.ids import keys
if __package__:
    from .test_global_adjacent_quotes import expected
else:
    from test_global_adjacent_quotes import expected


# Shared anchors, different operative predicates. Synthetic contrasts from
# R110d readings 77/289, 83/204, 98/337, 162/355 and 228.
PAIRS = {
    'Pacific': ('Act 2011', 'commences immediately', 'commences by notice'),
    'regional': ('publicación oficial', 'rige desde la', 'reglaméntese tras la'),
    'municipal': ('sur le portail', 'sera publié', 'prend effet dès sa publication'),
    'gazette': ('in the Gazette', 'shall appear', 'enters in to force up on publication'),
    'RTL': ('النشر', 'يعمل به من تاريخ', 'يعمل به بعد (تسعين) يوما من تاريخ'),
}


class PublicationRoles(unittest.TestCase):
    def test_contrast(self):
        for group, (anchor, first, second) in PAIRS.items():
            with self.subTest(group=group):
                expressions = []
                for predicate in (first, second):
                    text = (anchor + ' ' + predicate if group == 'Pacific'
                            else predicate + ' ' + anchor)
                    data = text.encode()
                    h = hashlib.sha256(data).hexdigest()
                    i = data.index(anchor.encode())
                    j = i + len(anchor.encode())
                    spans = [(h, a, b) for a, b in ((0, i), (i, j), (j, len(data))) if a < b]
                    words = keys.enacted_text({h: data}, spans)
                    expr = keys.pexpr_key(words)
                    self.assertEqual((words, expr), expected(text))
                    expressions.append(expr)
                self.assertNotEqual(*expressions)
