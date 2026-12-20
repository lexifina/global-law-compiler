"""Non-reassignment (RFC 8141): audit two subsets of ONE frozen edition.

The keys here are not URNs. The transferable invariant is that disappearance
from a sample does not transfer an identifier. Not for legal succession.
"""
import unittest


def ledger(rows):
    """Only unambiguous, independently witnessed frozen slots can be replayed."""
    owners, slots = {}, {}
    for work, address, p, e in rows:
        slot = work, address
        if not all((work, address, p, e)) or slot in slots or p in owners:
            raise ValueError('missing or ambiguous witness')
        owners[p] = slot
        slots[slot] = p, e
    return slots


def audit(before, after):
    owners = {pair: slot for slot, pair in before.items()}
    moved = rebound = cross_work = 0
    for slot, pair in after.items():
        p, e = before[slot]
        if e != pair[1]:
            raise ValueError('not a frozen wording')
        moved += p != pair[0]
        if pair in owners and owners[pair] != slot:
            rebound += 1
            cross_work += owners[pair][0] != slot[0]
    return moved, rebound, cross_work


class FrozenMembership(unittest.TestCase):
    def test_equal_words_do_not_authorise_transfer(self):
        rows = [('A', '1', 'p1', 'e'), ('A', '2', 'p2', 'e'), ('B', '2', 'p3', 'e')]
        old = ledger(rows)
        self.assertEqual(audit(old, ledger(rows[:0:-1])), (0, 0, 0))
        reranked = ledger([('A', '2', 'p1', 'e'), ('B', '2', 'p2', 'e')])
        self.assertEqual(audit(old, reranked), (2, 2, 1))

    def test_new_pair_can_still_mean_churn(self):
        old = ledger([('A', '1', 'p1', 'x'), ('A', '2', 'p2', 'y')])
        self.assertEqual(audit(old, ledger([('A', '2', 'p1', 'y')])), (1, 0, 0))

    def test_refuse_insufficient_evidence(self):
        row = ('A', '1', 'p1', 'x')
        for other in [('B', '1', 'p1', 'x'), ('A', '1', 'p2', 'y'), ('B', '', 'p3', 'z')]:
            with self.assertRaises(ValueError):
                ledger([row, other])
        with self.assertRaises(ValueError):
            audit(ledger([row]), ledger([('A', '1', 'p1', 'y')]))
