"""FLAG-40187: the numbered items of a French decision order are the decision's own labels, not citations."""
import unittest

from compiler.frontends.p6courts import cites

BODY = "Vu l\u2019article 1er bis du code civil.\n"
ORDER = ("Article 1er : Annulation.\n"
         "Article 1er bis : Application de l\u2019article 2 du code civil.\n"
         "Article 1er ter : Renvoi.\n"
         "Article 2 : Notification.")


def leg(text, court="fr-cass"):
    return [text[a:b] for a, b, _, k, _ in cites.find(court, text) if k == "legislation"]


class OrderLabels(unittest.TestCase):
    def test_numbered_order(self):
        for marker in ("DÉCIDE :", "D E C I D E", "DECIDE", "DÉCIDE :\n----------"):
            with self.subTest(marker=marker):
                self.assertEqual(leg(BODY + marker + "\n" + ORDER),
                                 ["article 1er bis du code civil", "article 2 du code civil"])

    def test_quoted_order_is_kept(self):
        t = "Le code dispose : \u00ab\n" + ORDER + "\n\u00bb."
        self.assertEqual(leg(t), ["Article 1er", "Article 1er bis", "article 2 du code civil",
                                  "Article 1er ter", "Article 2"])

    def test_cue_inside_quote_is_ignored(self):
        t = "Il cite : \u00ab DÉCIDE :\n" + ORDER + "\n\u00bb."
        self.assertEqual(len(leg(t)), 5)

    def test_line_start_citation_without_colon(self):
        t = BODY + "DÉCIDE :\nArticle 2 du code civil applicable."
        self.assertEqual(leg(t), ["article 1er bis du code civil", "Article 2 du code civil applicable"])

    def test_not_starting_at_one(self):
        t = BODY + "DÉCIDE :\nArticle 3 : Rejet.\nArticle 4 : Notification."
        self.assertEqual(leg(t), ["article 1er bis du code civil", "Article 3", "Article 4"])

    def test_text_between_cue_and_first_label(self):
        t = BODY + "DÉCIDE :\nAu vu de ce qui précède :\nArticle 1er : Rejet."
        self.assertEqual(leg(t), ["article 1er bis du code civil", "Article 1er"])

    def test_sequence_stops_when_not_ascending(self):
        t = BODY + "DÉCIDE :\nArticle 1er : Rejet.\nArticle 2 : Frais.\nArticle 1er : du code."
        self.assertEqual(leg(t), ["article 1er bis du code civil", "Article 1er"])


if __name__ == "__main__":
    unittest.main()
