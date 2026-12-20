"""Preserve the complete French legal locator, including ordinal and letter."""
from compiler.frontends.p6courts import cites
import pytest


@pytest.mark.parametrize('locator', ['article 1er', 'ARTICLE 29K', 'articles 1er et 2'])
def test_locator(locator):
    s = locator + ' du code civil.'
    spans = cites.find('fr-cass', s)
    assert any(a == 0 and b >= len(locator) for a, b, *_ in spans)
