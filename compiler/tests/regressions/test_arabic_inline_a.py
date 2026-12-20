"""Jordan: consecutive article numbers also occur inline before a dash."""
from importlib.util import find_spec
import unittest


@unittest.skipUnless(find_spec("compiler.frontends.repoact") is not None, "requires repoact frontend")
class ArabicArticle(unittest.TestCase):
    def starts(self, gap):
        from compiler.frontends.repoact import adapter
        from glcv import keys
        doc = "نظام خاص\n"
        expected = []
        for i in range(1, 7):
            expected.append(len(doc.encode()))
            doc += f"المادة {i}{gap}يسمى هذا النظام نظام الإدارة ويعمل به من تاريخ نشره في الجريدة الرسمية ويطبق في جميع المحافظات.\n"
        act = "1967/system/6"
        row = dict(unit="n:jo", act=act, path=act + ".txt", work="w:n:jo/" + act,
                   expression="current", holding="n:jo", retrieved_from="file:/fixture/test.txt",
                   retrieved_at="2026-12-15T00:00:00Z")
        out = {}
        adapter.emit(out, row, doc.encode(), keys, "test")
        self.assertEqual([n["segments"][0][1] for n in out["node"]
                          if n["kind"] == "provision"], expected)

    def test_inline(self):
        self.starts("- ")

    def test_detached(self):
        self.starts("\n")
