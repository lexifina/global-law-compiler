"""Display checks must not depend on a tag starting with an ASCII letter."""
from xml.etree import ElementTree as ET
from importlib.util import find_spec as _find_spec
from unittest import SkipTest as _SkipTest

if _find_spec("compiler.frontends.taxast") is None:
    raise _SkipTest("compiler.frontends.taxast is not integrated on this branch")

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
