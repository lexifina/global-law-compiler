"""Display checks must not depend on a tag starting with an ASCII letter."""
from xml.etree import ElementTree as ET
from compiler.frontends.taxast import spans


def test_xml_names():
    failures = []
    for tag in ('p','p_1','α','税'):
        s = f'<{tag} x="715">3</{tag}>'
        assert ET.fromstring(s).text == '3'
        assert spans.check('3',s) in spans.EXACT
        if spans.check('715',s) in spans.EXACT:
            failures.append(tag)
    assert not failures


def test_name_char_boundaries():
    for name in ('x\u0301', 'x·', 'x\u203f', '\U00010000', '\U000effff'):
        s = f'<{name} x="715">3</{name}>'
        assert spans.check('715', s) not in spans.EXACT
        assert spans.check('3', s) in spans.EXACT
    for bad in ('3', '\u0301', '\U000f0000'):
        assert not spans.TOKEN.fullmatch(f'<{bad}>')
    assert spans.check('715', '3 < 715 > 2') in spans.EXACT
