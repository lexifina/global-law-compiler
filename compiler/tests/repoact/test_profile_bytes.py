"""A missing-source digest does not identify any publication."""
from hashlib import sha256

from compiler.frontends.repoact.ownership import Guard


def test_skip_empty_digests_only():
    record = dict(unit='n:de', path='law', title='Act')
    table = {sha256(b'').hexdigest(): 'missing', sha256(b'law').hexdigest(): 'verified'}
    route = Guard(['n:de'], tax_sha=table)
    assert route(record, b'law') == ('profile', {'upstream_file': 'verified'})
    assert route(record, b'') == ('emit', {})
    assert route(dict(record, title='Tax Act'), b'')[0] == 'held'
    assert len(table) == 2
