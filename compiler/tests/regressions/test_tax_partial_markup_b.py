"""An extraction window need not contain the closing non-content tag."""
import pytest


@pytest.mark.parametrize('tag', ['script', 'style'])
@pytest.mark.parametrize('end', ['', '/', ' data-x'])
def test_partial_noncontent(tag, end):
    from compiler.frontends.taxast.spans import check, EXACT
    close = '</' + tag + end + '>' if end else ''
    assert check('100', '<p>rate</p><' + tag + '>100' + close) not in EXACT
    assert check('100', '<p>100</p>') in EXACT
