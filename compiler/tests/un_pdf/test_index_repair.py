"""A damaged label needs both a preceding sequence and an exact listed title."""
import unittest
from compiler.frontends.un_pdf import adapter


def provisions(text):
    data = text.encode()
    return [(s, info[:2]) for k, s, _, info, _ in adapter.plan(data, [(1, 0, len(data))])
            if k == "provision"]


class IndexRepair(unittest.TestCase):
    index = ("Table des matières\nArticle 1 - Objet\nArticle 2 - Portée\n"
             "Article 3 - Définitions\nArticle 4 - Assistance à la\n"
             "             population\nArticle 5 - Durée\n\n")
    prefix = ("Article 1\nObjet\nTexte applicable.\nArticle 2\nPortée\nTexte applicable.\n"
              "Article 3\nDéfinitions\nTexte applicable.\n")
    damaged = "Ar t i \u04411e 4\n\nASSISTANCE A\nLA POPULATION\nTexte applicable.\n"
    final = "Article \u041f\nDURÉE\nTexte applicable.\n"

    def test_printed_bytes_and_numbers(self):
        pre = self.index + self.prefix
        self.assertEqual(provisions(pre + self.damaged + self.final)[3:], [
            (len(pre.encode()), ("Ar t i \u04411e 4", 4)),
            (len((pre + self.damaged).encode()), ("Article \u041f", 5))])

    def test_require_evidence(self):
        for pre, body in [(self.prefix, self.damaged),
                          (self.index + self.prefix, self.damaged.replace("4", "6")),
                          (self.index + self.prefix, self.damaged.replace("POPULATION", "VILLE")),
                          (self.index + self.prefix, self.final)]:
            with self.subTest(body=body):
                self.assertNotIn(len(pre.encode()), dict(provisions(pre + body)))
