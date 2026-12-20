"""S1: UAX #15 §1.4, concatenation is not normalization closed."""
import unicodedata as ud
import unittest
from xml.etree import ElementTree as ET

from compiler.frontends.clml import adapter


class TestInlineNFC(unittest.TestCase):
    def check_text(self, fragment):
        data = ("<Legislation><Body><P><Text>" + fragment +
                " <Strong>duty</Strong></Text></P></Body></Legislation>").encode()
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
