"""Footnotes between lines must not overlap a paragraph sibling."""
from importlib.util import find_spec
import unittest


@unittest.skipUnless(find_spec("compiler.frontends.pdffam") is not None, "requires pdffam frontend")
class InterruptedParagraph(unittest.TestCase):
    def test_footnote_in_division(self):
        from compiler.frontends.pdffam.adapter import build
        pre = "CHAPTER I\nOrdinary paragraph.\n1. Inserted by Act 2.\nRest of paragraph.\n"
        sections = "".join(f"{i}. Short title.—The following rules apply to each person.\n"
                           "Another sentence.\n" for i in range(1, 4))
        text = (pre + sections).encode()
        root, _ = build(text, [(1, 0, len(text))])
        division, = [n for n in root.children if n.kind == "division"]
        self.assertEqual(sum(n.kind == "provision" for n in division.children), 3)

        def descendants(n):
            for child in n.children:
                yield child
                yield from descendants(child)

        note, = [n for n in descendants(division) if n.kind == "editorial"]
        a, b = note.span()
        self.assertEqual(text[a:b], b"1. Inserted by Act 2.")
        spans = sorted(c.span() for c in division.children)
        for (_, end), (start, _) in zip(spans, spans[1:]):
            self.assertLessEqual(end, start)
