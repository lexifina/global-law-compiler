"""Upper-case cross references should not introduce a provision."""
from importlib.util import find_spec
import unittest


def paths(mark):
    from compiler.frontends.repoact import adapter
    from glcv import keys
    act = "gazette/2003/04/08/example/text"
    row = dict(unit="n:tr", act=act, path=act + ".txt", work="w:n:tr/" + act,
               expression="current", holding="n:tr", retrieved_from="file:/fixture/test.txt",
               retrieved_at="2026-12-15T00:00:00Z")
    doc = f"Merkez Yönetmeliği\nMadde 1 – Bu Yönetmeliğin\n{mark} uygulanır.\nMadde 2 – Son.\n"
    out = {}
    adapter.emit(out, row, doc.encode(), keys, "test")
    return ["/".join(n["ext"]["path"]) for n in out["node"] if n["kind"] == "provision"]


@unittest.skipUnless(find_spec("compiler.frontends.repoact") is not None, "requires repoact frontend")
class RangeCase(unittest.TestCase):
    def test_capitalization_does_not_add_an_article(self):
        for gap in (" ", "\n"):
            for tail in ("uyarınca", "UYARINCA", "MADDELERİ"):
                with self.subTest(gap=gap, tail=tail):
                    self.assertEqual(paths(f"MADDE{gap}4-6 {tail}"), ["art:1", "art:2"])

    def test_number_starting_the_body_is_allowed(self):
        self.assertEqual(paths("MADDE 4 – 6 ay sonra"), ["art:1", "art:4", "art:2"])
