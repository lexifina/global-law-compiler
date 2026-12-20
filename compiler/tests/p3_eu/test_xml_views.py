"""Formex's namespace-aware scanner and the shared character-data view."""
from collections import defaultdict

import pytest

from compiler.frontends.common import xmlspan
from compiler.frontends.fmx import scan as fmx


@pytest.mark.parametrize('reader', [xmlspan, fmx])
def test_character_data_and_byte_boundaries(reader):
    # Physical CR, CR from a reference, and references inside CDATA must
    # remain distinguishable up to projection by the Formex adapter.
    inner = ('<P x="a&amp;b" z:x="c">§&#xA0;A&#13;\r\n<![CDATA[&lt;]]>'
             '<HT>e\u0301</HT><!-- skip -->𠮷</P>').encode()
    data = b'\xef\xbb\xbf<ACT xmlns:z="urn:z">' + inner + b'</ACT>'
    els, tokens = reader.scan(data)
    p = els[1]
    assert data[p.start:p.end] == inner
    assert p.attrs == {'x': 'a&b', 'z:x': 'c'}
    assert reader.ns_map(els, 2) == {'z': 'urn:z'}
    assert [reader.text_of(data, t) for t in tokens] == ['§\xa0A\r\r\n', '&lt;', 'e\u0301', '𠮷']
    by_el = defaultdict(list)
    for t in tokens:
        by_el[t[2]].append(t)
    assert reader.el_text(data, els, by_el, 1) == '§\xa0A\r\r\n&lt;e\u0301𠮷'
    assert reader.xml_refs('&#38;lt;') == '&lt;'


def test_formex_namespace_scope():
    els, _ = fmx.scan(b'<ACT xmlns:z="urn:a"><z:P xmlns:z="urn:b"/><z:P/>'
                      b'<X xmlns="urn:c"><P xmlns=""/></X><u:P/></ACT>')
    assert [e.ns for e in els] == ['', 'urn:b', 'urn:a', 'urn:c', '', 'unbound:u']
    assert fmx.ns_map(els, 1) == {'z': 'urn:b'}
    assert fmx.ns_map(els, 2) == {'z': 'urn:a'}
    assert fmx.ns_map(els, 4) == {'z': 'urn:a', '': ''}
