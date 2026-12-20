"""A reference to a snapshot is not necessarily the source receipt."""
from tlogb_known import unchanged
import pytest


@pytest.mark.parametrize('description,accepted', [
    ('no dataset release recorded', False), ('DOI unavailable', False), ('dataset', False),
    ('dataset 2026-01-01', True), ('repository snapshot {sha}', True),
    pytest.param('snapshot unavailable; rejected commit: {sha}', False, marks=pytest.mark.xfail(unchanged('frontends/courts'), raises=AssertionError, reason='FLAG-20163 on 75039bed')),
    pytest.param('not retrieved from repository commit {sha}', False, marks=pytest.mark.xfail(unchanged('frontends/courts'), raises=AssertionError, reason='FLAG-20163 on 75039bed')),
])
def test_receipt_requires_positive_evidence(description, accepted):
    from compiler.frontends.courts.adapter import provenance
    row = provenance(dict(source=description.format(sha='a' * 40)))
    assert (row['robots_state'] == 'bulk_release') == accepted
    assert bool(row.get('release') or row.get('commit')) == accepted


def test_unchecked_locator_is_not_negative_evidence(tmp_path, monkeypatch):
    from compiler.frontends.courts import adapter, ident
    monkeypatch.setattr(adapter.inventory, 'ROOT', str(tmp_path))
    out = {}
    row = dict(decision_id='d', fetched_at='2026-12-14T00:00:00Z')
    data = b'DECIDE :\n\nArticle 1er : rejet. Voir ECLI:FR:CE:2016:123456.'
    adapter.emit(out, 'fr-ce', row, 'd.txt', data, ident.Minter(), 'r')
    refs = out['reference']
    assert refs
    for ref in refs:
        assert ref['resolution'] == 'ambiguous'
        assert ref['ext']['holdings_checked'] is False
        assert ref['explanation']
