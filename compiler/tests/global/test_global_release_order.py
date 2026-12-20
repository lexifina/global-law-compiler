"""A retained copy must not override withdrawal in either ingestion order."""
import hashlib
import unittest

from compiler.ids.tombstone import IdentityError, Tombstones, tombstone
from test_global_quote_owner import CASES


def challenge(h, reverse):
    rows = [tombstone(h, 'source', '2026-01-02', '2026-01-03T01:02:03Z',
                      'publisher', 'licence', None, retain) for retain in (False, True)]
    retained = Tombstones(rows[1:])
    retained.check_served([h])
    order = rows[::-1] if reverse else rows
    store = Tombstones.from_blob(Tombstones(order).snapshot())
    store.check_extends(rows)
    if store.of(h) != order:
        raise AssertionError('history changed')
    for check, args, expected in [(retained.check_extends, rows, 'tombstone_removed'),
                                  (store.check_served, [h], 'revoked_text_served')]:
        try:
            check(args)
        except IdentityError as exc:
            if exc.code != expected:
                raise
        else:
            raise AssertionError(expected)


class ReleaseOrder(unittest.TestCase):
    def test_revocation_precedence(self):
        for name, marker in CASES.items():
            for reverse in (False, True):
                with self.subTest(name=name, reverse=reverse):
                    challenge(hashlib.sha256(marker.encode()).hexdigest(), reverse)
