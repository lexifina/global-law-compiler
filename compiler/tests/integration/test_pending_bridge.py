"""Do not treat a legacy address as an issued citation to a new tree."""
import unittest

if __package__:
    from .pending_bridge import bridge
else:
    from pending_bridge import bridge


A, B = 'a' * 20, 'b' * 20
P, Q = 'p:prefix-1-' + A, 'p:prefix-2-' + B


class TestBridge(unittest.TestCase):
    def test_no_blind_fallback(self):
        c = bridge([P], [(B, 'x')], 'blank')
        self.assertEqual((c['absent'], c['new rows'], c['singleton']), (1, 1, 0))

    def test_same_expression_cannot_disambiguate(self):
        c = bridge([P], [(A, 'x'), (A, 'x')], 'blank')
        self.assertEqual((c['multiple'], c['many e'], c['singleton']), (1, 0, 0))

    def test_many_expressions(self):
        c = bridge([P], [(A, 'x'), (A, 'y')], 'blank')
        self.assertEqual((c['multiple'], c['many e'], c['ambiguous rows']), (1, 1, 2))

    def test_singleton_can_be_empty(self):
        c = bridge([P, Q], [(B, 'x'), (A, 'blank')], 'blank')
        self.assertEqual((c['singleton'], c['empty singleton']), (2, 1))

    def test_unissued_rows_counted_separately(self):
        c = bridge([], [(B, 'x'), (B, 'y')], 'blank')
        self.assertEqual((c['new groups'], c['new rows'], c['new singletons']), (1, 2, 0))

    def test_duplicate_old_folds_block(self):
        with self.assertRaises(ValueError):
            bridge([P, 'p:other-' + A], [(A, 'x')], 'blank')

    def test_reject_malformed(self):
        for p in ('p:bad', 'n:unit-' + A, 'p:unit-0' + B, 'p:unit-' + 'z' * 20):
            with self.assertRaises(ValueError):
                bridge([p], [], 'blank')
