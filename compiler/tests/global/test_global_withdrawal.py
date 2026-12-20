"""A permanent withdrawal must survive input reuse and readback edits."""
import unittest
from compiler.ids.tombstone import tombstone, Tombstones, IdentityError


class Withdrawal(unittest.TestCase):
    def test_source(self):
        h = 'a'*64
        def make(s):
            return tombstone(s,'source','2026-01-02','2026-01-03T01:02:03Z',
                             'publisher','licence',None,False)
        with self.assertRaises(IdentityError):
            make(h+'\n')
        for route in ('input','readback'):
            with self.subTest(route=route):
                row = make(h)
                store = Tombstones([row])
                with self.assertRaises(IdentityError):
                    store.check_served([h])
                obj = row if route=='input' else store.of(h)[0]
                try:
                    obj['text_retained'] = True
                except TypeError:
                    pass
                with self.assertRaises(IdentityError):
                    store.check_served([h])
