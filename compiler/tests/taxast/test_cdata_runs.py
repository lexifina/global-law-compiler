import pytest
from compiler.frontends.taxast import spans


@pytest.mark.parametrize('run', ['10<![CDATA[00]]>', '<![CDATA[10]]>00',
    '<![CDATA[10]]><![CDATA[00]]>', '10<![CDATA[]]>00',
    '&#49;0<![CDATA[00]]>', '<![CDATA[10]]>&#48;0'])
def test_run(run):
    src = '<p>' + run + '</p>'
    assert spans.check('1000', src) in spans.EXACT
    assert spans.check('10', src) not in spans.EXACT
    assert spans.check('00', src) not in spans.EXACT
    assert spans.check('10 00', src) not in spans.EXACT
    assert spans.check('10 | 00', src) not in spans.EXACT


def test_literal_and_delimiters():
    src = '<p>A<![CDATA[&amp;<b>]]>B</p>'
    assert spans.check('A&amp;<b>B', src) in spans.EXACT
    for wrong in ('CDATA', 'A&B', 'A&<b>B', 'A &amp;<b> B'):
        assert spans.check(wrong, src) not in spans.EXACT
