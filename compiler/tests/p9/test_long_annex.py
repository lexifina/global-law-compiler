"""A long annex title after the act's body starts an annex zone; the same words as an article's text do not."""
import unittest
from compiler.frontends.multilang import labels

TITLE = ("Annexe à l'arrêté royal modifiant l'arrêté royal du 4 octobre 2013 concernant la prospection "
         + "et l'exploration " * 40)


class LongAnnex(unittest.TestCase):
    def rows(self, text, lang="fr"):
        return [(r["key"], r["scope"], r["suffix"]) for r in labels.segment(text, lang)]

    def test_long_title(self):
        self.assertGreater(len(TITLE), 600)
        text = ("Arrête :\n\nArt. 1. Texte.\n\nArt. 2. Fin.\n\n" + TITLE + "\n\n"
                "Article 1er Emploi des termes 1. Les termes.\n\nArticle 2 Prospection 1. La prospection.\n\n"
                "Annexe IV auprès du Règlement relatif à la prospection " + "x " * 300 + "\n\n"
                "Article 2 Garantie du titre 2.1 Le contractant.\n")
        r = self.rows(text)
        self.assertEqual([x[2] for x in r], [0] * len(r))
        self.assertEqual([x[:2] for x in r][:2], [("1", []), ("2", [])])
        self.assertEqual(r[-1][:2], ("2", ["ann:iv"]))

    def test_article_text_not_annex(self):
        text = ("Besluit :\n\n### Artikel 1.\n\nBijlage I bij het besluit van de Vlaamse Regering van 27 april 2007 "
                "betreffende de kenmerken " + "waartoe het onderzoek " * 12 + "wordt vervangen.\n\n### Artikel 2.\n\nSlot.\n")
        self.assertEqual(self.rows(text, "nl"), [("1", [], 0), ("2", [], 0)])


if __name__ == "__main__":
    unittest.main()
