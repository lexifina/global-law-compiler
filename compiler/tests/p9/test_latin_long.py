"""Longer Latin ordinal suffixes are not hidden by shorter ones (terdecies, not ter)."""
import unittest
from compiler.frontends.multilang import labels


class LatinLong(unittest.TestCase):
    def test_long_suffixes(self):
        for s, k in [("Article 4terdecies. Objet.", "4terdecies"), ("Art. 4quaterdecies. Objet.", "4quaterdecies"),
                     ("Art. 4ter. Objet.", "4ter"), ("Art. 7sexdecies. x", "7sexdecies"),
                     ("Art. 3quater. x", "3quater"), ("Art. 9undecies. x", "9undecies")]:
            with self.subTest(s=s):
                self.assertEqual(labels.heading(s)["key"], k)


if __name__ == "__main__":
    unittest.main()
