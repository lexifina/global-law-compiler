import pytest
from compiler.frontends.taxast import spans


@pytest.mark.parametrize('shown,src,wrong', [
    ('5', '<p>5</p>', '<p>5</p>'),
    ('10', '<p a="x > 42">10</p>', '42'),
    ('5', '<p><?meta 42?>5</p>', '42'),
    ('20', '<p><!--<![CDATA[10]]>-->20</p>', '10'),
    ('1000', '<p>10<!--note-->00</p>', '10'),
    ('1000', '<p>10<?meta x?>00</p>', '10 00'),
])
def test_syntax(shown, src, wrong):
    assert spans.check(shown, src) in spans.EXACT
    assert spans.check(wrong, src) not in spans.EXACT


@pytest.mark.parametrize('src', ['1 < 2', '3 > 2', 'a <= b', '5%'])
def test_plain(src):
    assert spans.check(src, src) == 'T0'
