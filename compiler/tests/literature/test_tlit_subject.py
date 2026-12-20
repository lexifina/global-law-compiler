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
