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


def test_calendar_controls():
    assert provenance({'source': 'dataset 2024-02-29'})['release']
    assert not provenance({'source': 'snapshot 2023-02-29'})['release']
    assert provenance({'source': 'DOI:10.1000/example'})['release']


def test_archive_dates():
    def archive(stamp):
        return provenance({'source': 'exact official ZIP',
                           'official_url': 'https://example.invalid/files-' + stamp + '.zip'})
    assert archive('20240229-235959')['release']
    for bad in ['20230229', '20240001', '20240229-246060']:
        assert archive(bad)['retrieval_gap']
