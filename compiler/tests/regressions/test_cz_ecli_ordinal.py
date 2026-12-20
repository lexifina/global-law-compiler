"""FLAG-40154: a printed ECLI is read to its printed end. A Czech "-st." opinion ordinal is never cut
to the shorter prefix (that prefix names another decision); a terminal sentence stop stays outside."""
import unittest
from compiler.frontends.courts import adapter
from compiler.frontends.courts.families import jx, fam_cz


def raws(text):
    return [c["raw"] for c in jx.citations(text, fam_cz.leg, fam_cz.case) if c["raw"].startswith("ECLI:")]


class CzEcliOrdinal(unittest.TestCase):
    def test_extents(self):
        for head in ("理由 ", "المادة ٣ ", "มาตรา ๑ ", "viz ", "("):
            for end in ("17.1", "Pl.US-st.17.2024.1", "17-st.2", "Pl.US.3.96.1", "Pl.US-st.3.96.1"):
                with self.subTest(head=head, end=end):
                    tok = "ECLI:CZ:US:2024:" + end
                    self.assertEqual(raws(head + tok + "."), [tok])
                    self.assertEqual(raws(head + tok + ", a dále"), [tok])

    def test_no_prefix(self):
        t = "srov. ECLI:CZ:US:1996:Pl.US-st.3.96.1 a nález"
        self.assertNotIn("ECLI:CZ:US:1996:Pl.US", [r for r in raws(t) if r != "ECLI:CZ:US:1996:Pl.US-st.3.96.1"])

    def test_overlong_abstains(self):
        for tok in ("ECLI:CZ:US:2024:" + "A" * 90, "ECLI:CZ:US:2024:" + "A" * 70 + "-st.2"):
            with self.subTest(tok=tok[-8:]):
                t = "viz " + tok + " konec"
                self.assertEqual([m.group(0) for m in jx.ECLI.finditer(t)], [])
                b = t.encode()
                for c in jx.citations(t, fam_cz.leg, fam_cz.case):   # whatever survives the adapter guard is whole
                    if adapter._ecli_whole(b, len(t[:c["start"]].encode()), len(t[:c["end"]].encode())):
                        self.assertEqual(c["raw"], tok)

    def test_whole_guard(self):
        b = "viz ECLI:CZ:US:1996:Pl.US-st.3.96.1.".encode()
        s = b.index(b"ECLI")
        self.assertFalse(adapter._ecli_whole(b, s, s + len("ECLI:CZ:US:1996:Pl.US")))
        self.assertTrue(adapter._ecli_whole(b, s, s + len("ECLI:CZ:US:1996:Pl.US-st.3.96.1")))


if __name__ == "__main__":
    unittest.main()
