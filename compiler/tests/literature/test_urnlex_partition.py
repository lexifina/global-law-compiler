"""URN:LEX partition names against our label keys (EXP-30219).

draft-spinosa-urn-lex-22 (14 May 2024, an independent submission, not a standard):
section 3.3 folds case, section 3.4 transliterates to ASCII, section 4.3 writes an
ordinal (Roman, "1 deg", apex) as an Arabic numeral, section 5.8 makes
~partition-id unique within the document. Applied to the label_raw of 21 European
indexes (about 4.9 million labels), the 4.3 rule alone merges 2,217 pairs of
distinct sibling provisions (pt 1,124, nl 497, cz 353, es 143, be 101 ...): treaty
and amending acts print "Article I" and "Article 1" side by side.

Our address keys must therefore keep Roman and Arabic numbers, superscripts and
accented headings apart. Case is folded by several label canonicalisers, like
URN:LEX 3.3; the measured hazard is small (47 case-only sibling pairs, mostly index
artefacts, a few real ones such as nl amvb/1998/125 "Artikel 6A.2" and
"Artikel 6a.2") and is tracked as FLAG-30123 (risk), recorded here as xfail.
"""
import re
import unicodedata
import unittest

import pytest

_ROM = re.compile(r"^(?=[ivxlcdm]+$)m{0,4}(cm|cd|d?c{0,3})(xc|xl|l?x{0,3})(ix|iv|v?i{0,3})$")


def _rom(s):
    v = {"i": 1, "v": 5, "x": 10, "l": 50, "c": 100, "d": 500, "m": 1000}
    t = 0
    for a, b in zip(s, s[1:] + " "):
        t += -v[a] if b != " " and v[b] > v[a] else v[a]
    return str(t)


def urn(label):
    """Partition-name normalisation per draft sections 3.3, 3.4, 4.3 (as measured)."""
    s = unicodedata.normalize("NFKD", label.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    toks = [t for t in re.split(r"[^a-z0-9\-_'=()]+", s) if t]
    return ".".join(_rom(t) if _ROM.match(t) else t for t in toks)


# Same-parent sibling pairs found in the indexes; each pair is two provisions.
ROMAN = [("\u010cl\u00e1nek I", "\u010cl\u00e1nek 1"),      # cz sb/1926/202
         ("ARTIGO I", "ARTIGO 1"),                        # pt acordo/1980/173316
         ("Article III", "Article 3"),                    # fr arrete-2007-06-19
         ("Artikel I", "Artikel 1"),                      # nl amvb/1989/262
         ("\u010clanak III", "\u010clanak 3")]            # hr odluka/2007/2672
ACCENT = [("Secci\u00f3n III", "Seccion III")]            # es BOE-A-1991-2552
SUPER = [("Article 24\u00b2", "Article 242")]
CASE = [("Artikel 6A.2", "Artikel 6a.2"), ("Artikel 11A", "Artikel 11a")]


def _canons():
    out = []
    for mod in ("clml.labels", "fmx.labels", "publisher.labels"):
        try:
            m = __import__("compiler.frontends." + mod, fromlist=["canon"])
            out.append((mod, m.canon))
        except Exception:
            pass
    try:
        from compiler.frontends.multilang import labels as ml
        out.append(("multilang.norm_label", ml.norm_label))
    except Exception:
        pass
    return out


class TestHazard(unittest.TestCase):
    def test_urnlex_would_merge(self):
        for a, b in ROMAN + ACCENT + SUPER + CASE:
            with self.subTest(a=a):
                self.assertEqual(urn(a), urn(b))


class TestOurKeys(unittest.TestCase):
    def setUp(self):
        self.canons = _canons()
        if not self.canons:
            pytest.skip("no label canonicaliser on this branch")

    def test_roman_and_arabic_apart(self):
        for name, f in self.canons:
            for a, b in ROMAN:
                with self.subTest(canon=name, a=a):
                    self.assertNotEqual(f(a), f(b))

    def test_superscript_apart(self):
        for name, f in self.canons:
            for a, b in SUPER:
                with self.subTest(canon=name, a=a):
                    self.assertNotEqual(f(a), f(b))

    @pytest.mark.xfail(reason="FLAG-30123: case is folded like URN:LEX 3.3", strict=False)
    def test_case_apart(self):
        for name, f in self.canons:
            for a, b in CASE:
                self.assertNotEqual(f(a), f(b), name)


class TestCoreText(unittest.TestCase):
    def test_norm_text_keeps_case_and_accent(self):
        canon = pytest.importorskip("compiler.ids.canon")
        for a, b in ROMAN + ACCENT + SUPER + CASE:
            with self.subTest(a=a):
                self.assertNotEqual(canon.norm_text(a), canon.norm_text(b))


class TestEeGit(unittest.TestCase):
    def test_ee_superscript(self):
        labels = pytest.importorskip("compiler.frontends.ee_git.labels")
        self.assertNotEqual(labels.canon("\u00a7 24\u00b2"), labels.canon("\u00a7 242"))


if __name__ == "__main__":
    unittest.main()
