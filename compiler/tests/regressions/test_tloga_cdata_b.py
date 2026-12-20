"""A CDATA string contains literal text, not an element or character reference."""
import pytest
from importlib.util import find_spec as _find_spec
from unittest import SkipTest as _SkipTest

if _find_spec("compiler.frontends.taxast") is None:
    raise _SkipTest("compiler.frontends.taxast is not integrated on this branch")

from compiler.frontends.taxast import spans

@pytest.mark.parametrize('payload, literal', [('ab','a<SUP>b'),('a^b','a<SUP>b'),('x & y','x &amp; y')])
def test_literal(payload,literal):
    source='<![CDATA['+literal+']]>'
    assert spans.check(literal,source) in spans.EXACT
    assert spans.check(payload,source) not in spans.EXACT
