"""Shared scanner fixture. Tests copied from the parsing literature lane (glc-tlpar) sandbox,
compiler/tests/test_common_spans.py, sha256 bf90c462ebb84ec854215f4cff4b6d49cf823c6d744b68a147d5027e535632c8;
only this docstring and the path set-up are added."""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))
import unittest as u
import xml.etree.ElementTree as ET
from compiler.frontends.common.byte_bounds import utf8_bounds
from compiler.frontends.common.xmlspan import scan, ns_map, text_of, xml_text_of, ScanError

class Bounds(u.TestCase):
    def test_offsets(self):
        for value in ['', 'A\r\n', '六𠮷e\u0301', '§12']:
            points = list(range(len(value)+1))[::-1] + [0]
            result = utf8_bounds(value, iter(points))
            self.assertEqual(result, {k:len(value[:k].encode()) for k in points})
            for a, b in zip(sorted(result), sorted(result)[1:]):
                self.assertEqual(value.encode()[result[a]:result[b]].decode(), value[a:b])
        self.assertEqual(utf8_bounds('A六', [1]), {1:1})
        self.assertEqual(utf8_bounds('A六', []), {})

    def test_errors(self):
        for point in [-1, 2, True, 0.0, '1']:
            with self.assertRaises((ValueError, TypeError)):
                utf8_bounds('a',[point])
        with self.assertRaises(UnicodeError):
            utf8_bounds('a\ud800', [0])

class Tokens(u.TestCase):
    def test_independent(self):
        for value in ['<r>1<![CDATA[2]]>3</r>', '<r>x&#x20;&#38;lt;<![CDATA[&gt;]]></r>',
                      '\ufeff<r a=">">六<c/>e\u0301𠮷</r>', '<r>\r\n&#13;<![CDATA[a\rb]]></r>',
                      '<r><!-- comment -->a<b>c</b>d</r>']:
            raw = value.encode()
            elements, tokens = scan(raw)
            oracle = ET.fromstring(raw)
            self.assertEqual(''.join(oracle.itertext()), ''.join(xml_text_of(raw,t) for t in tokens))
            self.assertEqual(elements[0].attrs, oracle.attrib)
            for e in elements:
                self.assertEqual(raw[e.start:e.start+1], b'<')
                self.assertEqual(raw[e.end-1:e.end], b'>')

    def test_compat(self):
        raw = b'<r>\r\n&#13;<![CDATA[a\rb]]></r>'
        _, tokens = scan(raw)
        self.assertEqual(''.join(text_of(raw,t) for t in tokens), '\r\n\ra\rb')
        self.assertEqual(''.join(xml_text_of(raw,t) for t in tokens), '\n\ra\nb')

    def test_binding(self):
        raw = b'<r xmlns:p="urn:1"><p:a xmlns:p="urn:2" p:k="2" k="3"/><p:b/></r>'
        els,_ = scan(raw)
        self.assertEqual(ns_map(els,1)['p'],'urn:2')
        self.assertEqual(ns_map(els,2)['p'],'urn:1')
        self.assertEqual(els[1].attrs['k'],'3')

    def test_bad_inputs(self):
        for raw in (b'<a></b>',b'<a/><b/>',b'<a>',b'<r>\xff</r>',b''):
            with self.assertRaises(ScanError): scan(raw)
