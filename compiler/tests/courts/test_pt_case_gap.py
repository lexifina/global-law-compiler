"""FLAG-40206: a Portuguese case citation typeset across a blank line stays one reference in one paragraph."""
import unittest
from compiler.frontends.courts import adapter as A, families


def gaps(t):
    x = A.jx.extract(t, families.family("pt-tc"))
    return A.glue_gaps(t, x["citations"])


class CaseGap(unittest.TestCase):
    def test_joined(self):
        for tok in ("Acórdão\n\nn.º 318/2023", "Acórdão do\n\nTC n.º 576/2014", "Ac.\n\nn.º 509/2002",
                    "processo\n\n701/2025", "Acórdão do\n\nTribunal Constitucional nº 98/2004",
                    "Acórdão\n\n(com o n.º 206/2026)"):
            with self.subTest(tok=tok):
                t = "Veja-se o " + tok + ", acima.\n\nConclusão."
                self.assertEqual(gaps(t), {t.index("\n\n")})

    def test_controls(self):
        # the blank line after the citation ends the paragraph; a dated list keeps its cuts
        t = "Veja-se o Acórdão n.º 318/2023.\n\nConclusão."
        self.assertEqual(gaps(t), set())
        t = "Acórdão\n\nnº 638/2017\n\n04-10-2017\n\nDivergência"
        self.assertEqual(gaps(t), {7})


if __name__ == "__main__":
    unittest.main()
