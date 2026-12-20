"""FLAG-20264: an unresolved page is not one paragraph."""
from importlib.util import find_spec
import unittest

if find_spec("compiler.frontends.un_pdf") is None:
    raise unittest.SkipTest("requires un_pdf")
from compiler.frontends.un_pdf import adapter


class Keys:
    @staticmethod
    def tree_id(*args):
        return "t"

    @staticmethod
    def node_key(tree, path):
        return str(path)


class Page(unittest.TestCase):
    def test_parallel(self):
        for chapter, article in [("Chapter", "ARTICLE"), ("Capítulo", "ARTÍCULO"),
                                 ("Chapitre", "ARTICLE")]:
            with self.subTest(chapter=chapter):
                text = "\n\n".join(a.ljust(width) + b for a, width, b in [
                    (chapter + " I", 73, article + " 2"),
                    (" GENERAL PROVISIONS", 55, "Duties of the parties"),
                    (" " * 18 + article + " 1", 60, "Every person shall"),
                    ("    Definitions", 55, "comply with these rules."),
                    ("Any person means a person who", 55, "The second duty is to comply.")])
                b = text.encode()
                out = {}
                ex = dict(text=b, page_map=[(1, 0, len(b))], pages=1, blank=[],
                          replaced=0, raw_sha256=adapter.sha(b), stream_pages=1)
                adapter.emit(out, dict(id="mtdsg-v-3", path="a.pdf"), b"pdf", Keys, "r", ex)
                leaves = out["node"][1:]
                self.assertEqual(["unparsed"], [r["kind"] for r in leaves])
                self.assertEqual([0, len(b)], leaves[0]["segments"][0][1:3])
