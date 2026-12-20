"""A source invalidation must not silently change its subject across profiles."""
import unittest
from compiler.store import check_tombstone, StoreError


def notice(**extra):
    row = dict(subject_kind='source', subject='a' * 64, reason='licence',
               observed_at='2026-12-15T10:00:00Z', date_basis='publisher',
               on='2026-12-15', text_retained=False)
    return dict(row, **extra)


class SourceInvalidation(unittest.TestCase):
    def test_agreement(self):
        for extra in ({}, {'source_sha256': 'a' * 64}):
            self.assertEqual(check_tombstone(notice(**extra))['source_sha256'], 'a' * 64)

    def test_conflict(self):
        with self.assertRaises(StoreError):
            check_tombstone(notice(source_sha256='b' * 64))

    def test_calendar(self):
        for extra in ({'on': '2026-02-29'}, {'observed_at': '2026-12-15T25:00:00Z'}):
            with self.subTest(extra=extra), self.assertRaises(StoreError):
                check_tombstone(notice(**extra))


def test_mixed_batch_and_disk_conflict(store):
    import json
    import pytest
    conflict = notice(source_sha256='b' * 64)
    with pytest.raises(StoreError):
        store.revoke([notice(), conflict])
    assert store.revocations() == {}
    dest = store.root / 'revocations' / ('b' * 64 + '.json')
    dest.write_text(json.dumps(conflict))
    with pytest.raises(StoreError):
        store.revocations()


def test_legacy_and_leap():
    legacy = notice(source_sha256='a' * 64, on='2024-02-29')
    del legacy['subject'], legacy['subject_kind']
    assert check_tombstone(legacy) == legacy


def test_strict_form():
    import pytest
    for extra in [dict(subject_kind='work'), dict(subject=None), dict(on='2024-02-29\n'),
                  dict(observed_at='2024-02-29T23:59:59Z\n'), dict(on='２０２４-02-29')]:
        with pytest.raises(StoreError):
            check_tombstone(notice(source_sha256='a' * 64, **extra))
