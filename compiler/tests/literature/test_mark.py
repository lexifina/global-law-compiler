"""RFC 3986 §§3.2, 3.2.3: reject non-digit ports without losing mentions."""
import pytest
from compiler.frontends.clml.adapter import parse_uri


@pytest.mark.parametrize('authority', ['www.legislation.gov.uk:bad',
                                       'www.legislation.gov.uk:99999',
                                       '@www.legislation.gov.uk'])
def test_unknown_authority_does_not_resolve(authority):
    assert parse_uri('https://' + authority + '/id/uksi/2001/4') == (None, None, None)


def test_known_id():
    assert parse_uri('https://www.legislation.gov.uk/id/uksi/2001/4') == ('id', 'uksi/2001/4', '')
