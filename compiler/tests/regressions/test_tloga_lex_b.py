"""Delimiters inside XML syntax do not expose hidden tokens."""
from xml.etree import ElementTree as ET
from importlib.util import find_spec as _find_spec
from unittest import SkipTest as _SkipTest

if _find_spec("compiler.frontends.taxast") is None:
    raise _SkipTest("compiler.frontends.taxast is not integrated on this branch")

from compiler.frontends.taxast import spans


def test_quoted_end():
    check_hidden('<p x="> 715 ">3</p>')


def test_commented_section():
    check_hidden('<p><!-- <![CDATA[715]]> -->3</p>')


def check_hidden(src):
    assert ''.join(ET.fromstring(src).itertext()) == '3'
    assert spans.check('715', src) not in spans.EXACT
    assert spans.check('3', src) in spans.EXACT
    assert spans.check('715', '<p><![CDATA[715]]></p>') in spans.EXACT
