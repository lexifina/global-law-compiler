import pytest
desig = pytest.importorskip('compiler.frontends.gazette.desig')


@pytest.mark.parametrize('s', ['1 § i lagen', '3. cikk szerint', 'regulation 2 of the principal regulations'])
def test_wrapped_reference(s):
    c = desig.classify_line(s)
    assert not c or not desig.starts_provision(s, c)
