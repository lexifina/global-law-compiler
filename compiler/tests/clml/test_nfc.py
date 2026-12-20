"""Whole-text NFC across token joins (FLAG-30105). The first five cases are taken from the literature
lane's test (glc-tlit, compiler/tests/literature/test_nfc.py, S1: UAX #15 section 1.4, concatenation is
not closed under normalisation); the rest are added here for the token ranges."""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))
import unicodedata as ud
import unittest
from xml.etree import ElementTree as ET

from compiler.frontends.clml import adapter

FRAG = ["cafe&#x301;", "<Emphasis>cafe</Emphasis>&#x301;", "cafe<!--note-->&#x301;",
        "q&#x315;<!--note-->&#x300;", "&#x1100;<!--note-->&#x1161;", "&#x1100;<!--a-->&#x1161;<!--b-->&#x11A8;",
        "a<!--x-->&#x323;<!--y-->&#x302;", "e<!--x-->&#x302;&#x301; e&#x301;", "&#xAC00;<!--x-->&#x11A8;",
        "<Emphasis>e</Emphasis><Emphasis>&#x301;</Emphasis>x", "A&#x30A;<!--x-->", "&#x212B;<!--x-->&#x301;",
        "x<!--c-->&#x0915;&#x093C;", "\u00e9<!--c-->"]


def doc(fragment):
    return ("<Legislation><Body><P><Text>" + fragment +
            " <Strong>duty</Strong></Text></P></Body></Legislation>").encode()


class TestInlineNFC(unittest.TestCase):
    def check_text(self, fragment):
        data = doc(fragment)
        expected = ud.normalize("NFC", "".join(ET.fromstring(data).itertext())).encode()
        text, _, els, ext, _, _ = adapter.parse(data)
        start, end = next(ext[e.i] for e in els if e.name == "Strong")
        self.assertEqual(text[start:end], b"duty")
        self.assertEqual((start, end), (len(expected) - 4, len(expected)))
        self.assertEqual(text, expected)

    def test_unsplit(self):
        self.check_text("cafe&#x301;")

    def test_inline(self):
        self.check_text("<Emphasis>cafe</Emphasis>&#x301;")

    def test_comment(self):
        self.check_text("cafe<!--note-->&#x301;")

    def test_reorder(self):
        self.check_text("q&#x315;<!--note-->&#x300;")

    def test_hangul(self):
        self.check_text("&#x1100;<!--note-->&#x1161;")

    def test_more(self):
        for f in FRAG:
            with self.subTest(f=f):
                self.check_text(f)

    def test_ranges(self):
        """Every token range lies on character boundaries, ranges do not overlap and keep file order, and
        the text outside them is blank: a composed cluster goes to one token, never split."""
        for f in FRAG:
            with self.subTest(f=f):
                text, _, els, ext, texts, rng = adapter.parse(doc(f))
                s = text.decode("utf-8")
                self.assertTrue(ud.is_normalized("NFC", s))
                rs = [r for r in rng if r is not None]
                self.assertEqual(rs, sorted(rs))
                pos = 0
                for a, b in rs:
                    self.assertGreaterEqual(a, pos)
                    text[a:b].decode("utf-8")
                    self.assertEqual(text[pos:a].strip(), b"")
                    pos = b
                self.assertEqual(text[pos:].strip(), b"")

    def test_merged_count(self):
        adapter.parse(doc("cafe<!--note-->&#x301;"))
        self.assertEqual(adapter.build_text.merged, 1)
        adapter.parse(doc("plain words"))
        self.assertEqual(adapter.build_text.merged, 0)


class TestNFCFuzz(unittest.TestCase):
    def test_random(self):
        """Random token sequences over starters, marks of several classes, Hangul jamo and syllables,
        singletons and a composing vowel sign, split by comments and inline elements: the text is NFC of the
        whole and the ranges partition it (every non-blank token's range is inside the text, in order)."""
        import random
        rnd = random.Random(30105)
        pool = ["a", "e", "q", " ", "\u0301", "\u0300", "\u0315", "\u0323", "\u0302", "\u1100", "\u1161",
                "\u11a8", "\uac00", "\u212b", "\u0b47", "\u0b3e", "\u0344", "\u00e9", "x"]
        joins = ["<!--c-->", "<Emphasis>", "</Emphasis>", ""]
        for _ in range(3000):
            parts, open_ = [], False
            for _ in range(rnd.randint(1, 8)):
                parts.append("".join("&#x%X;" % ord(rnd.choice(pool)) for _ in range(rnd.randint(1, 3))))
                j = rnd.choice(joins)
                if j == "<Emphasis>" and not open_:
                    open_ = True
                elif j == "</Emphasis>" and open_:
                    open_ = False
                elif j.startswith("<") and j != "<!--c-->":
                    j = ""
                parts.append(j)
            if open_:
                parts.append("</Emphasis>")
            data = doc("".join(parts))
            exp = ud.normalize("NFC", "".join(ET.fromstring(data).itertext())).encode()
            text, _, els, ext, texts, rng = adapter.parse(data)
            self.assertEqual(text, exp, parts)
            start, end = next(ext[e.i] for e in els if e.name == "Strong")
            self.assertEqual(text[start:end], b"duty")
            pos = 0
            for r in rng:
                if r is None:
                    continue
                self.assertGreaterEqual(r[0], pos, parts)
                text[r[0]:r[1]].decode("utf-8")
                pos = r[1]


if __name__ == "__main__":
    unittest.main()
