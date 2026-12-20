import pytest

@pytest.mark.parametrize('port',['bad','99999'])
def test_uk_unsupported_uri_not_fatal(port):
    from compiler.frontends.clml import adapter
    assert adapter.parse_uri('https://legislation.gov.uk:'+port+'/id/uksi/2000/1')[0] is None
