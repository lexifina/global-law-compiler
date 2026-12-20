"""Verdict rules. The first table is the literature lane's (glc-tlpar sandbox, compiler/tests/test_verdicts.py,
sha256 641ba9e5a33645d3f5ffeb715700261d743e5350f0a44277212d42ccdef4841a) with the expected denominators
added; then the review cases of 15 Dec 21:11 UTC (red then green on the same key, short denominators,
no validator rows) and the shard outcome."""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))
import unittest
from compiler.frontends.common.verdicts import classify, combine, shard_outcome

A, B = 'C01_replay_source', 'C03_replay'
ONE = {A: 1, B: 1}


def result(k, ok=True, n=1):
    return {'check': k, 'ok': ok, 'den': n}


class Coverage(unittest.TestCase):
    def test_examples(self):
        full = {A: True, B: True}
        examples = [([result(A), result(B)], full, 'pass'),
                    ([result(B)], full, 'unknown'),
                    ([result(B, False)], full, 'fail'),
                    ([result(A, n=0), result(B, n=0)], full, 'unknown'),
                    ([result(B)], {A: False, B: True}, 'pass'),
                    ([result(B)], {B: True}, 'unknown'),
                    ([], {A: False, B: False}, 'not_applicable'),
                    ([result(A, False), result(B)], {A: False, B: True}, 'fail'),
                    ([result(A), result(B), result(B)], full, 'unknown'),
                    ([result(A), result(B), result('other', False)], full, 'pass'),
                    ([result(B, False), result(B)], full, 'fail')]
        for rows, app, want in examples:
            with self.subTest(rows=rows, app=app):
                self.assertEqual(classify(iter(rows), [A, B], app, ONE), want)

    def test_strict_types(self):
        for invalid in [True, None, 1.0, '1', -1, 0]:
            self.assertEqual(classify([result(A, n=invalid)], [A], {A: True}, {A: 1}), 'unknown')
        for invalid in [1, None, 'true']:
            self.assertEqual(classify([result(A, invalid)], [A], {A: True}, {A: 1}), 'unknown')
        self.assertEqual(classify([], [], {}, {}), 'unknown')
        for want in [None, 0, -1, True, 1.0]:
            self.assertEqual(classify([result(A)], [A], {A: True}, {A: want}), 'unknown')

    def test_any_red_wins(self):
        full = {A: True, B: True}
        for rows in ([result(A), result(B, False), result(B)], [result(A), result(B), result(B, False)],
                     [result(B, False)] + [result(A)] * 2):
            with self.subTest(rows=rows):
                self.assertEqual(classify(rows, [A, B], full, ONE), 'fail')

    def test_expected_denominator(self):
        # two as-received texts: one replay row over one text is not a pass
        self.assertEqual(classify([result(A, n=1)], [A], {A: True}, {A: 2}), 'unknown')
        self.assertEqual(classify([result(A, n=2)], [A], {A: True}, {A: 2}), 'pass')
        self.assertEqual(classify([result(A, n=3)], [A], {A: True}, {A: 2}), 'unknown')
        self.assertEqual(classify([result(A, n=1)], [A], {A: True}, {}), 'unknown')

    def test_out_of_scope_row(self):
        self.assertEqual(classify([result(A), result(B)], [A, B], {A: False, B: True}, ONE), 'unknown')

    def test_no_validator_rows(self):
        replay = classify([result(A)], [A], {A: True}, {A: 1})
        validator = classify([], ['V'], {'V': True}, {'V': 5})
        self.assertEqual((replay, validator), ('pass', 'unknown'))
        self.assertEqual(combine(replay, validator), 'unknown')

    def test_combine(self):
        for vs, want in [((), 'unknown'), (('pass',), 'pass'), (('pass', 'not_applicable'), 'pass'),
                         (('not_applicable',), 'not_applicable'), (('pass', 'fail'), 'fail'),
                         (('unknown', 'fail'), 'fail'), (('pass', 'unknown'), 'unknown'), (('pass', 'x'), 'unknown')]:
            with self.subTest(vs=vs):
                self.assertEqual(combine(*vs), want)


def att(i, s='emitted', c=True):
    return {'id': i, 'status': s, 'complete': c}


class Shard(unittest.TestCase):
    def test_publishable(self):
        o = shard_outcome(['a', 'b', 'c'], [att('a'), att('b'), att('c', 'held', None)], 0)
        self.assertTrue(o['publish'])
        self.assertEqual((o['listed'], o['attempted'], o['emitted'], o['complete_trees'], o['held'], o['error']),
                         (3, 3, 2, 2, 1, 0))

    def test_not_publishable(self):
        cases = [(['a'], [att('a')], 1, 'exit'), (['a'], [att('a')], None, 'exit'),
                 (['a', 'b'], [att('a')], 0, 'ids differ from the shard list'),
                 (['a'], [att('a'), att('a')], 0, 'duplicate id'),
                 (['a'], [att('a'), att('z')], 0, 'ids differ from the shard list'),
                 (['a'], [att('a', 'emitted', False)], 0, 'incomplete tree'),
                 (['a'], [att('a', 'error')], 0, 'error'), (['a'], [att('a', 'done')], 0, 'unknown status')]
        for listed, rows, code, reason in cases:
            with self.subTest(reason=reason, rows=rows, code=code):
                o = shard_outcome(listed, rows, code)
                self.assertFalse(o['publish'])
                self.assertIn(reason, o['reasons'])

    def test_exit_zero_is_not_enough(self):
        o = shard_outcome(['a', 'b'], [att('a'), att('b', 'error')], 0)
        self.assertEqual((o['exit_code'], o['publish'], o['error']), (0, False, 1))
    def test_invalid_ids(self):
        # Coach 21:23:29Z probe: listed=[None] with an emitted complete attempt id None and exit 0 was publishable.
        bad = [None, '', '  ', 5, b'a']
        for v in bad:
            with self.subTest(listed=v):
                o = shard_outcome([v], [att('a')], 0)
                self.assertFalse(o['publish']); self.assertIn('invalid id', o['reasons'])
            with self.subTest(attempt=v):
                o = shard_outcome(['a'], [att('a'), dict(att('a'), id=v)], 0)
                self.assertFalse(o['publish']); self.assertIn('invalid id', o['reasons'])
            with self.subTest(both=v):
                o = shard_outcome([v], [dict(att('a'), id=v)], 0)
                self.assertFalse(o['publish']); self.assertIn('invalid id', o['reasons'])
        o = shard_outcome(['a'], [{'status': 'emitted', 'complete': True}], 0)
        self.assertFalse(o['publish']); self.assertIn('invalid id', o['reasons'])
        o = shard_outcome([None], [{'id': None, 'status': 'emitted', 'complete': True}], 0)
        self.assertFalse(o['publish'])

    def test_unhashable_ids(self):
        # Coach 21:49Z: list or dict ids raised TypeError at set(); they must give invalid id, never raise.
        for v in ([], {}, ['a'], {'a': 1}, set()):
            with self.subTest(listed=repr(v)):
                o = shard_outcome([v], [att('a')], 0)
                self.assertFalse(o['publish']); self.assertIn('invalid id', o['reasons'])
            with self.subTest(attempt_alone=repr(v)):
                o = shard_outcome(['a'], [dict(att('a'), id=v)], 0)
                self.assertFalse(o['publish']); self.assertIn('invalid id', o['reasons'])
            with self.subTest(both=repr(v)):
                o = shard_outcome([v], [dict(att('a'), id=v)], 0)
                self.assertFalse(o['publish']); self.assertIn('invalid id', o['reasons'])

    def test_invalid_attempts_alone(self):
        for v in (None, '', '  ', 5, b'a'):
            with self.subTest(attempt_alone=repr(v)):
                o = shard_outcome(['a'], [dict(att('a'), id=v)], 0)
                self.assertFalse(o['publish']); self.assertIn('invalid id', o['reasons'])

    def test_empty_shard(self):
        o = shard_outcome([], [], 0)
        self.assertFalse(o['publish']); self.assertIn('empty shard list', o['reasons'])


if __name__ == '__main__':
    unittest.main()
