"""The printed label must lead the heading line, and byte separators are decoded once.

Two consumer findings on the shared helper (FLAG-40164, FLAG-40166), each with the
smallest failing input and the controls that must keep working.
"""
import unittest

from compiler.frontends.common.enacted_spans import enacted_spans


class Tally:
    def __init__(self):
        self.c = {}

    def inc(self, k, n=1):
        self.c[k] = self.c.get(k, 0) + n


def run(text, label, **kw):
    data = text.encode("utf-8")
    t = Tally()
    sp = enacted_spans(data, "h", ["h", 0, len(data)], label, t, **kw)
    return [data[a:b].decode("utf-8") for _, a, b in sp], t.c


class LabelLeads(unittest.TestCase):
    def test_quoted_label_is_not_a_lead(self):
        for line in ("Repeal section 3 of the Act\nbody", "Abrogation de l'article 3\nbody",
                     "废止第三条 的规定\nbody", "In section 3 omit the words\nbody"):
            lab = "第三条" if "第三条" in line else ("article 3" if "article 3" in line else "section 3")
            with self.subTest(line=line):
                parts, c = run(line, lab)
                self.assertEqual(parts, [line])
                self.assertEqual(c, {"label_not_located": 1})

    def test_markup_before_label_is_still_a_lead(self):
        for line, lab, rest in (("## Article 3. Scope\nbody", "Article 3", "Scope"),
                                ("**Section 3** Scope\nbody", "Section 3", "** Scope"),
                                ("  (3) Scope\nbody", "(3)", "Scope"),
                                ("第三条　适用范围\nbody", "第三条", "　适用范围")):
            with self.subTest(line=line):
                parts, c = run(line, lab)
                self.assertEqual(parts[0], rest)
                self.assertEqual(c, {})

    def test_label_at_line_start_then_quoted_again(self):
        parts, c = run("Section 3 replaces section 3 of the old Act\nbody", "Section 3")
        self.assertEqual(parts[0], "replaces section 3 of the old Act")
        self.assertEqual(c, {})


class ByteSeparators(unittest.TestCase):
    def test_fullwidth_colon_given_as_bytes(self):
        parts, c = run("第三条：适用范围\nbody", "第三条", separators="\uff1a".encode("utf-8"))
        self.assertEqual(parts[0], "适用范围")
        self.assertEqual(c, {})

    def test_ascii_bytes_as_before(self):
        parts, _ = run("Article 3: Scope\nbody", "Article 3", separators=b" .:\t")
        self.assertEqual(parts[0], "Scope")

    def test_bytes_and_text_separators_agree(self):
        for line, lab in (("第三条：适用范围\nb", "第三条"), ("Art. 3. Scope\nb", "Art. 3"), ("§ 3\tScope\nb", "§ 3")):
            with self.subTest(line=line):
                self.assertEqual(run(line, lab, separators=" .:\t\uff1a".encode("utf-8")),
                                 run(line, lab, separators=(" ", ".", ":", "\t", "\uff1a")))


if __name__ == "__main__":
    unittest.main()
