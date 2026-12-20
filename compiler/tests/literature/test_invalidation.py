"""S8/S11: PROV invalidation is entity-specific, not a count of events."""
import unittest

from compiler.ids.canon import IdentityError
from compiler.ids.manifest import STORES, build
from compiler.ids.tombstone import Tombstones, tombstone


def notice(subject, retained=False):
    return tombstone(subject, 'source', None, '2026-01-01T00:00:00Z',
                     'first_seen_absent', 'unknown', None, retained)


def stores(*rows):
    return dict(dict.fromkeys(STORES, b''), tombstones=Tombstones(rows).snapshot())


class Invalidation(unittest.TestCase):
    def test_successor_preserves_exact_event(self):
        first = notice('a' * 64)
        other = notice('b' * 64)
        saved = stores(first)
        prior = build('g1', saved)
        later = notice('a' * 64, True)
        for replacement in (other, later):
            with self.assertRaises(IdentityError):
                build('g2', stores(replacement), prior, saved)
        extended = stores(later, first)
        self.assertEqual(build('g2', extended, prior, saved)['tombstone_rows'], 2)
        restored = Tombstones.from_blob(extended['tombstones'])
        self.assertTrue(restored.revoked(first['subject']))
        self.assertFalse(restored.revoked(other['subject']))
