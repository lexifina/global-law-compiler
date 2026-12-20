"""Mentions of a distribution method are not release identifiers."""
from compiler.frontends.courts.adapter import provenance


def test_release_evidence():
    words = ('no dataset release recorded', 'DOI unavailable', 'dataset')
    rows = [provenance({'source': word}) for word in words]
    assert not [r for r in rows if r.get('release') or not r.get('retrieval_gap')]


def test_invalid_evidence():
    assert provenance({'source': 'dataset 2020-03-01'})['release']
    bad = ['dataset 2026-19-39', 'not DOI:10.1000/example']
    assert not [s for s in bad if provenance({'source': s}).get('release')]
