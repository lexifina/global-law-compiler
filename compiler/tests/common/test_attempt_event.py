import unittest
from frontends.common.attempt_event import outcome, task_digest
from frontends.common.attempt_probe import summarize


class AttemptEvent(unittest.TestCase):
    key = bytes(range(32))
    args = ((b'example', b'ab', b'c'), b'input', b'pin')

    def test_repeated_task_and_round_trip(self):
        digest = task_digest(self.key, *self.args)
        self.assertEqual(digest, task_digest(self.key, *self.args))
        events = [outcome(digest, i, rc, 10, 2_900_010)
                  for i, rc in enumerate([2, -9, None, 0, 1, 0])]
        self.assertNotIn('example', repr(events))
        self.assertEqual(summarize(events)[digest], dict(attempts=6, failed=3,
                         unknown=1, failed_ms=6, recovered=1, trailing_failures=0))

    def test_authentication_and_boundaries(self):
        a, v, p = self.args
        inputs = [(self.key, a, v, p), (self.key[::-1], a, v, p),
                  (self.key, (b'example', b'a', b'bc'), v, p),
                  (self.key, (*a, b''), v, p), (self.key, a, b'inputp', b'in'),
                  (self.key, a, v, p+b'1')]
        self.assertEqual(6, len({task_digest(*t) for t in inputs}))

    def test_reject_incomplete_task(self):
        a, v, p = self.args
        for fields in [(b'short', a, v, p), (self.key, (), v, p), (self.key, b'cmd', v, p),
                       (self.key, (b'',), v, p), (self.key, (b'cmd', 'x'), v, p),
                       (self.key, a, b'', p), (self.key, a, v, b'')]:
            with self.assertRaises(ValueError):
                task_digest(*fields)

    def test_invalid_events(self):
        d = 'a'*64
        for row in [(d, 0, 0, 2, 1), (d, 0, 0, -1, 4), (d, 0, 0, 1, True),
                    ('bad', 0, 0, 0, 0), (d, -1, 0, 0, 0), (d, 0, True, 0, 0)]:
            with self.assertRaises(ValueError):
                outcome(*row)
