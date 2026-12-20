"""FLAG-10243: Turkish gazette texts in mixed case ("Madde"), with the number on the next line and an
em dash ("Madde\\n7 — ..."), open articles; "Geçici\\nMadde 1" is the provisional article gec:1."""
import unittest


def _paths(doc, act="gazette/2003/04/08/example/text"):
    from compiler.frontends.repoact import adapter
    from glcv import keys
    row = dict(unit="n:tr", act=act, path=act + ".txt", work="w:n:tr/" + act, expression="current",
               holding="n:tr", retrieved_from="file:/fixture/test.txt", retrieved_at="2026-12-15T00:00:00Z")
    out = {}
    adapter.emit(out, row, doc.encode(), keys, "test")
    return ["/".join(n["ext"]["path"]) for n in out["node"] if n["kind"] == "provision"]


def _doc(gap, dash="–"):
    doc = "Merkez Yönetmeliği\n"
    for i, title in enumerate(("Kuruluş", "Amaç", "Yürürlük"), 1):
        doc += f"{title}\nMadde{gap}{i} {dash} Bu Yönetmelik uygulanır.\n"
    return doc


class WrappedMixedCase(unittest.TestCase):
    def test_flat(self):
        self.assertEqual(_paths(_doc(" ")), ["art:1", "art:2", "art:3"])

    def test_wrap(self):                     # fails on f583a81: one 'text' span
        self.assertEqual(_paths(_doc("\n")), ["art:1", "art:2", "art:3"])

    def test_wrap_em_dash(self):             # fails on f583a81
        self.assertEqual(_paths(_doc("\n", "—")), ["art:1", "art:2", "art:3"])

    def test_upper_still(self):
        self.assertEqual(_paths(_doc("\n").replace("Madde", "MADDE")), ["art:1", "art:2", "art:3"])

    def test_provisional(self):              # fails on f583a81
        doc = _doc("\n") + "Geçici\nMadde 1 — Eski hükümler uygulanır.\nGeçici\nMadde 2 — Devredilir.\n"
        self.assertEqual(_paths(doc), ["art:1", "art:2", "art:3", "gec:1", "gec:2"])

    def test_number_line_without_dash_is_not_a_mark(self):
        doc = "Merkez Yönetmeliği\nMadde 1 – Bu\nMadde\n5 sayılı Kanun uygulanır.\nMadde 2 – Son.\n"
        self.assertEqual(_paths(doc), ["art:1", "art:2"])

    def test_inflected_word_is_not_a_mark(self):
        doc = "Merkez Yönetmeliği\nMadde 1 – Bu Kanunun 58 inci\nmaddesine göre.\nMadde 2 – Son.\n"
        self.assertEqual(_paths(doc), ["art:1", "art:2"])

    def test_lower_case_word_is_not_a_mark(self):
        doc = "Merkez Yönetmeliği\nMadde 1 – Bu\nmadde\n3 – uygulanır.\nMadde 2 – Son.\n"
        self.assertEqual(_paths(doc), ["art:1", "art:2"])


    def test_range_citation_is_not_a_mark(self):    # range "4-6 uyarınca" on the number line stays text
        doc = "Merkez Yönetmeliği\nMadde 1 – Bu Yönetmeliğin\nMadde\n4-6 uyarınca yapılır.\nMadde 2 – Son.\n"
        self.assertEqual(_paths(doc), ["art:1", "art:2"])

    def test_flat_range_citation_is_not_a_mark(self):
        doc = "Merkez Yönetmeliği\nMadde 1 – Bu Yönetmeliğin\nMADDE 4-6 maddeleri saklıdır.\nMadde 2 – Son.\n"
        self.assertEqual(_paths(doc), ["art:1", "art:2"])

    def test_body_opening_with_number_still_a_mark(self):   # "MADDE 2 – 5 sayılı Kanun" is an article
        doc = "Merkez Yönetmeliği\nMadde 1 – Bu.\nMadde\n2 – 5 sayılı Kanun uygulanır.\nMadde 3 – Son.\n"
        self.assertEqual(_paths(doc), ["art:1", "art:2", "art:3"])

if __name__ == "__main__":
    unittest.main()
