"""A line ending with an opener: an unclosed « earlier on that line is a mistyped closer; true nesting is kept."""
import unittest
from compiler.frontends.multilang import labels


class UnbalancedClose(unittest.TestCase):
    def rows(self, text, lang="fr"):
        return [(r["key"], r["scope"], r["suffix"]) for r in labels.segment(text, lang)]

    def test_typo_opener(self):
        text = ("Arrête :\n\nArt. 1. Texte.\n\n"
                "Art. 2. Dans le livre IIIbis du Code, il est inséré un chapitre intitulé « Subventions «\n\n"
                "Art. 508/19bis. Une subvention annuelle est prévue.\n\nLe Roi détermine les modalités. ».\n\n"
                "Art. 3. Le présent chapitre produit ses effets.\n\nArt. 4. Fin.\n")
        r = self.rows(text)
        self.assertIn(("508/19bis", ["art:2", "quote:_1"], 0), [(k.replace("%2F", "/"), s, x) for k, s, x in r])
        self.assertEqual(r[-2:], [("3", [], 0), ("4", [], 0)])

    def test_nested_close_inside_outer(self):
        text = ("Arrête :\n\nArt. 1. L'article 5 est remplacé par ce qui suit :\n\n"
                "« Art. 5. Les mots « le ministre\n\net le secrétaire ».\n\nArt. 6. Texte. »\n\nArt. 2. Fin.\n")
        r = self.rows(text)
        self.assertIn(("6", ["art:1", "quote:_1"], 0), r)
        self.assertEqual(r[-1], ("2", [], 0))


if __name__ == "__main__":
    unittest.main()
