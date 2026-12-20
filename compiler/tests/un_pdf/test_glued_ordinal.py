"""FLAG-20226: a glued ordinal is taken only as the next number of its own stream."""
import unittest
from compiler.frontends.un_pdf import adapter


def text(lines):
    return ("\n\n".join(lines) + "\n").encode()


class GluedOnly(unittest.TestCase):
    def heads(self, A):
        return [(r[3][1], r[1]) for r in adapter.plan(A, [(1, 0, len(A))]) if r[0] == "provision"]

    def test_next_number_taken(self):
        A = text(["Articulo 1", "Uno.", "Articulo 2", "Dos.", "Articulo3", "Tres.", "Articulo 4", "Cuatro."])
        self.assertEqual([n for n, _ in self.heads(A)], [1, 2, 3, 4])
        self.assertEqual(self.heads(A)[2][1], A.index(b"Articulo3"))

    def test_out_of_sequence_ignored(self):
        A = text(["Articulo 1", "Uno.", "Articulo 2", "Dos.", "Articulo9", "Nueve.", "Articulo 3", "Tres."])
        self.assertEqual([n for n, _ in self.heads(A)], [1, 2, 3])

    def test_glued_first_never_starts_a_run(self):
        A = text(["Articulo1", "Uno.", "Articulo2", "Dos."])
        self.assertEqual(self.heads(A), [])

    def test_inside_a_line_ignored(self):
        A = text(["Articulo 1", "Uno.", "Articulo 2", "conforme al Articulo3 del presente.", "Articulo 3", "Tres."])
        self.assertEqual([s for _, s in self.heads(A)][2], A.index(b"Articulo 3"))


if __name__ == "__main__":
    unittest.main()
