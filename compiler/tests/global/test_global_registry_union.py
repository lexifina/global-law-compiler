"""Independent fixture registries: equal words cannot establish continuity."""
import unittest


def owners(rows):
    """Index (key, address) pairs in a fixed, unambiguous address fixture."""
    reverse, forward = {}, {}
    for token, address in rows:
        if not token or not address:
            raise ValueError('missing binding')
        if reverse.setdefault(token, address) != address:
            raise ValueError('reassigned')
        if forward.setdefault(address, token) != token:
            raise ValueError('reminted')
    return reverse


class Union(unittest.TestCase):
    def test_collision_before_pair_collision(self):
        a, b = (('p1', 'e1'), 'act'), (('p1', 'e2'), 'code')
        self.assertEqual(len(owners([a, b])), 2)
        with self.assertRaisesRegex(ValueError, 'reassigned'):
            owners((pair[0], work) for pair, work in [a, b])

    def test_removed_owner_is_still_reserved(self):
        from compiler.ids.registry import Registry, from_blob
        registry = Registry()
        mint = lambda r: r.mint('provision', 'first_seen', 1)
        a, b = mint(registry), mint(registry)
        prior = [((a, 'same'), 'A'), ((b, 'same'), 'B')]
        with self.assertRaisesRegex(ValueError, 'reassigned'):
            owners(prior + [((mint(Registry()), 'same'), 'B')])
        resumed = from_blob(registry.snapshot())
        with self.assertRaisesRegex(ValueError, 'reminted'):
            owners(prior + [((mint(resumed), 'same'), 'B')])
        ledger = {work: pair for pair, work in prior}
        after = [(ledger[k], k) for k in 'BA']
        self.assertEqual(owners(prior + after), owners(prior))
        self.assertNotIn(mint(resumed), (a, b))
