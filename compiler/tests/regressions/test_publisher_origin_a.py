"""Two holdings can reuse both a relative path and the same published words."""
from importlib.util import find_spec
import unittest


@unittest.skipUnless(find_spec("compiler.frontends.publisher") and find_spec("compiler.ids"),
                     "requires publisher and identity")
class Origins(unittest.TestCase):
    def test_work_from_tree(self):
        from compiler.frontends.publisher import adapter, profiles, idkeys
        data = (b"<courtRules xmlns=\"http://xml.house.gov/schemas/uslm/1.0\"><courtRule>"
                b"<num>Rule 1.</num><content>Scope.</content></courtRule></courtRules>")
        for path in ("other.xml", "same.xml"):
            with self.subTest(second=path):
                out = {}
                for name, rel in (("a", "same.xml"), ("b", path)):
                    rec = dict(id=name, work="w:us/" + name, expression="2024",
                               original_url="https://example.invalid/" + name, holding=name,
                               path=rel, licence="test", retrieved_at=None, revision="0" * 40,
                               stated=None, ref_fn=lambda *args: None)
                    adapter.emit(out, rec, data, profiles.USLM, set(), idkeys, "dev")
                self.assertEqual(len({t["tree_id"] for t in out["tree"]}), 2)
                for tree, expected in zip(out["tree"], ("w:us/a", "w:us/b")):
                    works = {r["work"] for r in out["rendition"] if
                             r["rendition_id"] == tree["rendition"]}
                    self.assertEqual({tree["work"]} if tree.get("work") else works, {expected})
