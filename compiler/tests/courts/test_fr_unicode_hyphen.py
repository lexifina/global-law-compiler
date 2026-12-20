"""FLAG-40195: a Unicode hyphen (U+2010, U+2011) joins French article number components;
an en dash (U+2013) can print a range and does not join."""
import unittest
from compiler.frontends.courts.families import jx, fam_fr


def legs(text):
    return [(c["start"], c["end"], text[c["start"]:c["end"]])
            for c in jx.citations(text, fam_fr.leg, fam_fr.case)]


class UnicodeHyphen(unittest.TestCase):
    def test_whole_tokens(self):
        for token in ("article 32\u201111", "article L. 224\u20113\u20112", "article L. 224\u20114",
                      "article L. 224\u20116", "article R. 224\u20113", "article L. 224\u20103",
                      "article 1017-12", "article 1.1.1-9", "article 5.27"):
            with self.subTest(token=token):
                self.assertEqual([x[2] for x in legs(token)], [token])

    def test_offsets_in_sentence(self):
        text = "Vu l'article L. 224\u20113\u20112 du code ; considérant"
        hits = legs(text)
        self.assertTrue(hits)
        s, e, raw = hits[0]
        self.assertEqual(raw[:23], "article L. 224\u20113\u20112")
        self.assertEqual(text[s:e], raw)

    def test_en_dash_range_whole(self):
        # plural "articles 3–5" is a printed range: kept as one span with both endpoints,
        # never "articles 3" alone (FLAG-40207); singular "article 132–2" is one compound
        # number (FLAG-40195 residue, LU); a numeric tail after a period is not taken
        self.assertIn("articles 3\u20135", [x[2] for x in legs("articles 3\u20135")])
        self.assertNotIn("articles 3", [x[2] for x in legs("articles 3\u20135")])
        self.assertIn("article 132\u20132", [x[2] for x in legs("article 132\u20132")])
        self.assertIn("article 132\u20132", [x[2] for x in legs("article 132\u20132.")])
        self.assertNotIn("article 132\u20132", [x[2] for x in legs("article 132\u20132.3")])

if __name__ == "__main__":
    unittest.main()
