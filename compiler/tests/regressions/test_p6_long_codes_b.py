"""FLAG-20187: a shorter code is not the referent of a longer abbreviation."""
import pytest
from importlib.util import find_spec
from unittest import SkipTest

if find_spec('compiler.frontends.p6courts') is None:
    raise SkipTest('requires compiler.frontends.p6courts checkout')

from compiler.frontends.p6courts import cites


@pytest.mark.parametrize('source', ['art. 56 § 2 k.k.s.', 'art. 13 § 1 k.k.w.', 'art. 13 § 1 k.k.'])
def test_polish_long_codes(source):
    spans = cites.find('pl-nsa', source)
    assert any(a == 0 and b == len(source) and kind == 'legislation'
               for a, b, _, kind, _ in spans), spans
