import hashlib
import io
import random
import unittest
from frontends.common.draw_probe import check_draw


def stream(data):
    return io.BytesIO(data), hashlib.sha256(data).hexdigest()


def pack(ids):
    return ''.join(i+'\n' for i in ids).encode()


class Draw(unittest.TestCase):
    def test_parity(self):
        for n in (1, 1999, 2000, 2001, 50000):
            ids = [str(i).zfill(6) for i in range(n)]
            sample = random.Random(20261215).sample(ids, 2000) if n > 2000 else ids
            self.assertEqual(check_draw(*stream(pack(ids)), n, 20261215, reversed(sample)), tuple(sample))

    def test_only_lf(self):
        ids = ['a\rb', 'a\u0085', 'a\u2028b', 'é', '雪']
        self.assertEqual(check_draw(*stream(pack(ids)), 5, 0, ids), tuple(ids))

    def test_bad_framing_order_and_count(self):
        for data in (b'a\na\n', b'b\na\n', b'a\nb', b'a\n\n', b'a\n\xff\n',
                     b'a\n', b'a\nb\nc\n', b'a\r\nb\r\n'):
            with self.subTest(data=data), self.assertRaises(ValueError):
                check_draw(*stream(data), 2, 0, ['a', 'b'])

    def test_bad_sample(self):
        for sample in ([], ['a'], ['a', 'a'], ['b', 'x'], ['a', 'b', 'b']):
            with self.assertRaises(ValueError):
                check_draw(*stream(b'a\nb\n'), 2, 0, sample)

    def test_pin_and_types(self):
        for count, seed, h in ((True, 0, None), (1, False, None), (0, 0, None), (1, 0, '0'*64)):
            f, digest = stream(b'a\n')
            with self.assertRaises(ValueError):
                check_draw(f, h or digest, count, seed, ['a'])

    def test_wrong_seed_and_late_corruption(self):
        ids = [str(i).zfill(6) for i in range(50000)]
        sample = random.Random(3).sample(ids, 2000)
        for seed, tail in [(4, ids[-1]), (3, ids[-2])]:
            with self.assertRaises(ValueError):
                check_draw(*stream(pack(ids[:-1]+[tail])), len(ids), seed, sample)


class Ranked(unittest.TestCase):
    def test_independent_sorted_reference(self):
        from frontends.common.draw_probe import check_ranked
        for n in (5, 2000, 20201):
            ids = sorted('路径/x'+str(i) for i in range(n))
            draw = sorted(sorted(set(ids), key=lambda p: hashlib.sha256(
                ('seed\0'+p).encode()).hexdigest())[:2000])
            self.assertEqual(check_ranked(*stream(pack(ids)), n, 'seed', draw), tuple(draw))

    def test_not_interchangeable(self):
        from frontends.common.draw_probe import check_ranked
        ids = [str(i).zfill(6) for i in range(9000)]
        with self.assertRaises(ValueError):
            check_ranked(*stream(pack(ids)), len(ids), '3', random.Random(3).sample(ids, 2000))
        with self.assertRaises(ValueError):
            check_ranked(*stream(b'a\na\n'), 2, 's', ['a'])
        with self.assertRaises(ValueError):
            check_ranked(*stream(b'a\n'), 1, 's', ['b'])
        with self.assertRaises(ValueError):
            check_ranked(*stream(b'a\n'), 1, 1, ['a'])
