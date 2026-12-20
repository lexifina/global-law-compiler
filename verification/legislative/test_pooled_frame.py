from hashlib import sha256
from random import Random
from unittest import TestCase
from pooled_frame import frame


class TestFrame(TestCase):
    def setUp(self):
        self.a, self.b = [sha256(k).hexdigest() for k in (b'a', b'b')]
        self.left = [('x', 'n'), ('x', 'a')]
        self.right = [('z', 'q'), ('b', 'd')]

    def test_predeclared_order(self):
        n = 3
        seed, result = frame([(self.a, iter(reversed(self.left))),
                              (self.b, self.right)], n)
        raw = bytes.fromhex(self.a + self.b)
        self.assertEqual(seed, int.from_bytes(sha256(raw).digest()[:8], 'big'))
        self.assertEqual([key for slot, key in result],
                         Random(seed).sample(sorted(self.left + self.right), n))
        for slot, key in result:
            self.assertIn(key, (self.left, self.right)[slot])

    def test_closed(self):
        for digest, keys, size in [(self.a, self.right, 1), ('00', self.right, 1),
                                   (self.b, self.left, 2), (self.b, [('x', 'c')], 1),
                                   (self.b, self.right * 2, 1), (self.b, [], 1),
                                   (self.b, self.right, 0), (self.b, self.right, 5)]:
            with self.assertRaises(ValueError):
                frame([(self.a, self.left), (digest, keys)], size)
