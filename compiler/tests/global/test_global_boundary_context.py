"""Distinguish opening and continuation context from structural boundaries."""
import hashlib
import unittest

from test_global_quote_extent import CASES, absorb
from tlg_expected import known


def high(kind, text):
    raw = text.encode()
    h = hashlib.sha256(raw).hexdigest()
    node = dict(tree_id="T", kind=kind, node_key="n", segments=[[h, 0, len(raw)]])
    return {x.cls for x in absorb.scan_tree([node], {h: raw}.get) if x.conf == "high"}


@unittest.skipUnless(absorb, "requires shared absorption screen")
class BoundaryContext(unittest.TestCase):
    def test_boundaries(self):
        for name, text in CASES.items():
            with self.subTest(name=name, cls="division"):
                self.assertIn("division", high("provision", text + "\nThe rule applies.\nPart I\nScope"))
            with self.subTest(name=name, cls="signature"):
                self.assertIn("signature", high("paragraph", text + "\nThe rule applies.\n"
                                               "In witness whereof the undersigned have signed."))
            for space in ("", "\u00a0 \u00a0 "):
                with self.subTest(name=name, cls="annex", space=space):
                    self.assertIn("annex", high("provision", text + "\n第五條　本標準自發布日施行。\n\n"
                                                + space + "附表\n表格"))

    @known("FLAG-40247")
    def test_opening(self):
        for name, text in CASES.items():
            with self.subTest(name=name):
                self.assertNotIn("signature", high("recital", "W imieniu Rzeczypospolitej Polskiej\n\n"
                                                   "Prezydent Rzeczypospolitej Polskiej\n\n"
                                                   "podaje do wiadomości:\n" + text))

    @known("FLAG-40247")
    def test_continuation(self):
        for name, text in CASES.items():
            with self.subTest(name=name):
                self.assertNotIn("division", high("provision", "1\nPart I\n of the Example Act shall "
                                                  "extend to the territory.\n" + text))
