"""Markup syntax is not displayed provision text."""
import pytest
from xml.etree import ElementTree as ET
from importlib.util import find_spec as _find_spec
from unittest import SkipTest as _SkipTest

if _find_spec("compiler.frontends.taxast") is None:
    raise _SkipTest("compiler.frontends.taxast is not integrated on this branch")

from compiler.frontends.taxast import spans

@pytest.mark.parametrize('text,src',[('10','<p width="10">20</p>'),('10','<p><!--10-->20</p>'),('>','<p>5</p>')])
def test_noncontent(text,src):
    shown=''.join(ET.fromstring(src).itertext())
    assert text not in shown and spans.check(shown,src) in spans.EXACT
    assert spans.check(text,src) not in spans.EXACT
