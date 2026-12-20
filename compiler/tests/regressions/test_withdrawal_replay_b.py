"""A later receipt and a store reload cannot release withdrawn source bytes."""
import hashlib
import unittest


class WithdrawalReplay(unittest.TestCase):
    def test_permanent_for_every_basis(self):
        from compiler.ids.tombstone import SOURCE_REASONS, Tombstones, tombstone
        from compiler.ids.canon import IdentityError
        live = hashlib.sha256(b'live').hexdigest()
        for reason in SOURCE_REASONS:
            with self.subTest(reason=reason):
                h = hashlib.sha256(reason.encode()).hexdigest()
                old, new = [tombstone(h, 'source', None, f'2026-01-0{i}T00:00:00Z',
                                      'first_seen_absent', reason, None, retained)
                            for i, retained in [(1, False), (2, True)]]
                prior = Tombstones([old])
                for rows in ([old, new], [new, old], [old, new, old]):
                    store = Tombstones.from_blob(Tombstones(rows).snapshot())
                    store.check_extends(prior.rows)
                    store.check_served([live])
                    self.assertEqual(len(store.of(h)), 2)
                    for served in ([live, h], [h.upper()], [h + '\n']):
                        with self.assertRaises(IdentityError):
                            store.check_served(iter(served))
                with self.assertRaises(IdentityError):
                    Tombstones([new]).check_extends(prior.rows)
