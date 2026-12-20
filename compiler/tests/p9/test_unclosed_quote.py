"""An unclosed quotation in one amending article ends at the next article of the amending act."""
import unittest
from compiler.frontends.multilang import labels


class UnclosedQuote(unittest.TestCase):
    def rows(self, text, lang="fr"):
        return [(r["key"], r["scope"], r["suffix"]) for r in labels.segment(text, lang)]

    def test_next_amending_article(self):
        text = ("Arrête :\n\nArt. 1. Texte.\n\n"
                "Art. 2. A l'article 18 du même arrêté, le point 1 est remplacé par la disposition suivante : "
                "« 1. Par établissement, en tenant compte de la notion \"même fonction\".\n\n"
                "Art. 3. Dans l'article 19, § 4, du même arrêté, les alinéas sont remplacés : « Si la direction. "
                "»\n\nArt. 4. Fin.\n")
        self.assertEqual(self.rows(text), [("1", [], 0), ("2", [], 0), ("3", [], 0), ("4", [], 0)])

    def test_quoted_article_stays_quoted(self):
        text = ("Arrête :\n\nArt. 1. L'article 5 du même arrêté est remplacé par ce qui suit :\n\n"
                "« Art. 5. Le ministre.\n\nArt. 6. Le texte. »\n\nArt. 2. Fin.\n")
        r = self.rows(text)
        self.assertEqual([x[2] for x in r], [0] * len(r))
        self.assertIn(("6", ["art:1", "quote:_1"], 0), r)


if __name__ == "__main__":
    unittest.main()
