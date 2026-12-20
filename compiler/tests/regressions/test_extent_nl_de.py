"""FLAG-40161 (NL ordinal and authority) and FLAG-40163 (DE wrapped number, adjacent article).
One span per citation keeps its subdivisions and the act that follows."""
import unittest
from compiler.frontends.p6courts import cites


def spans(court, text):
    return [text[a:b] for a, b, _, kind, _ in cites.find(court, text) if kind == "legislation"]


class Extent(unittest.TestCase):
    def test_nl(self):
        for token in ("artikel 6 EVRM", "artikel 6, eerste lid, van het EVRM",
                      "artikel 8:1, tweede lid, van de Awb", "artikel 12 van de Grondwet",
                      "artikel 3:40 BW", "artikel 81, lid 1, RO"):
            with self.subTest(token=token):
                text = "«" + token + "»."
                self.assertEqual(spans("nl-hr", text), [token])

    def test_nl_list_kept(self):
        text = "de artikelen 3:40 en 3:44 BW."
        self.assertEqual(len(spans("nl-hr", "Zie artikel 3:40 en 3:44 BW.")), 1)

    def test_nl_no_prose(self):
        self.assertEqual(spans("nl-hr", "artikel 6 van het arrest."), ["artikel 6"])
        self.assertEqual(spans("nl-hr", "artikel 7, eerste lid, van de"), ["artikel 7, eerste lid"])

    def test_de(self):
        tokens = [t.replace("~", gap) for gap in (" ", "\n     ")
                  for t in ("§ 133 Abs. 3~Satz 3 VwGO", "Art. 9~Abs. 2 GG", "Art. 6~Abs. 1 EMRK")]
        tokens += ["Art.\n     33 Abs. 2 GG", "§\n     137 Abs. 2 VwGO"]
        for token in tokens:
            with self.subTest(token=token):
                text = "«" + token + "»."
                self.assertEqual(spans("de-bverwg", text), [token])

    def test_de_adjacent(self):
        text = "Art. 2 Abs. 1 Art. 3 Abs. 1 GG"
        self.assertEqual(spans("de-bverwg", text), ["Art. 2 Abs. 1", "Art. 3 Abs. 1 GG"])
        text = "§ 2 Abs. 1 § 3 VwGO"
        self.assertEqual(spans("de-bverwg", text), ["§ 2 Abs. 1", "§ 3 VwGO"])


if __name__ == "__main__":
    unittest.main()
