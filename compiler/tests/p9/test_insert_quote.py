"""Regressions for FLAG-40148 (nested quotation pairs) and FLAG-40149 (citation after a layout space)."""
import unittest
from compiler.frontends.multilang import labels

VALUES = ["section 3(1)", "art. 3 bis", "المادة ٣", "Art. 12 quater", "§ 12(a)", "第十二条"]


class NestedQuote(unittest.TestCase):
    def rows(self, value, left, right, outer=("«", "»")):
        return labels.segment(f"Art. 1. Insérer : {outer[0]}\nArt. 2. Le terme {left}{value}{right} est défini.\n"
                              f"Art. 3. La suite. {outer[1]}\nArt. 3. Disposition finale.", "fr")

    def check(self, result, left, value, right):
        quote = ["art:1", "quote:_1"]
        self.assertIn(left + value + right, result[1]["text"])
        self.assertEqual([(r["key"], r["scope"], r["suffix"]) for r in result],
                         [("1", [], 0), ("2", quote, 0), ("3", quote, 0), ("3", [], 0)])

    def test_inner_pairs(self):
        for left, right in [("", ""), ("“", "”"), ("„", "“"), ("„", "”"), ("‹", "›"), ('“', '"')]:
            for v in VALUES:
                with self.subTest(left=left, v=v):
                    self.check(self.rows(v, left, right), left, v, right)

    def test_outer_curly(self):
        r = self.rows("x", "«", "»", outer=("“", "”"))
        self.check(r, "«", "x", "»")

    def test_unclosed_inner_ends_with_outer(self):
        r = self.rows("x", "“", "", outer=("«", "»"))
        self.check(r, "“", "x", "")

    def test_stray_closer_stops(self):
        r = labels.segment("Art. 1. Texte » fin.\nArt. 2. Suite.\nArt. 2. Autre.", "fr")
        self.assertEqual([r_["scope"] for r_ in r], [[], [], []])


class CitationGap(unittest.TestCase):
    def test_gaps(self):
        for lang, head, tail in [("fr", "Art. 5", "de la loi est remplacé."),
                                 ("nl", "Artikel V 51", "van hetzelfde besluit vervalt."),
                                 ("de", "Artikel 5", "des Gesetzes wird ersetzt."),
                                 ("fr", "Art. 5", ", alinéa 2, est abrogé.")]:
            for gap in (" ", "\t", "\u00a0", "\u202f", "\u2009", "\u2007"):
                with self.subTest(lang=lang, gap=repr(gap)):
                    line = head + gap + tail
                    result = labels.segment("Art. 1. Texte.\n" + line + "\nArt. 2. Fin.", lang)
                    self.assertEqual([r["key"] for r in result], ["1", "2"])
                    self.assertIn(line, result[0]["text"])

    def test_raw_label_kept(self):
        line = "Art. 5. Texte."
        h = labels.heading(line)
        if h is not None:
            self.assertIn(h["label_raw"], line)


if __name__ == "__main__":
    unittest.main()
