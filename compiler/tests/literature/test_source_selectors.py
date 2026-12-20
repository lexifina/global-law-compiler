"""W3C Web Annotation: an XML selector need not select character data.

Diagnostic partition, not a change to the reference span contract.
"""
import hashlib
import unittest

from compiler.frontends.fmx import adapter
from compiler.frontends.fmx.scan import ns_map


def partition(data):
    _, _, elements, ext, *_ = adapter.parse(data)
    rows = list(adapter.references(elements, ext))
    source = hashlib.sha256(data).hexdigest()
    selectors = []
    for e in elements:
        if e.qname != 'LINK' or ext[e.i] is not None or not e.attrs.get('URI'):
            continue
        if ns_map(elements, e.i).get(''):
            continue
        selectors.append((source, e.start, e.end, e.attrs['URI']))
    return rows, selectors


class SelectorTest(unittest.TestCase):
    def test_distinct_source_locations(self):
        link = b'<LINK URI="urn:x"><NOTE NOTE.REF="n"/></LINK>'
        data = (b'<ACT><LINK URI="urn:x">A</LINK>' + link + link +
                b'<LINK/><LINK xmlns="urn:other" URI="urn:y"/></ACT>')
        rows, selectors = partition(data)
        self.assertEqual(len(rows), 1)
        self.assertEqual(len(set(selectors)), 2)
        self.assertEqual([data[s:t] for _, s, t, _ in selectors], [link, link])
        self.assertEqual([uri for *_, uri in selectors], ['urn:x', 'urn:x'])
