import io
import unittest
from hashlib import sha256

from .draw import digest_draw, index_draw


class Draw(unittest.TestCase):
    ids = ['act\t' + c for c in ('a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', '章', '章\u2028A')]
    rank = [0, 2, 6, 9, 7, 8, 5, 3, 1, 4]

    def rows(self, positions):
        return [self.ids[i] for i in positions]

    def rerank(self, data=None, **kwargs):
        raw = ''.join(i + '\n' for i in self.ids).encode() if data is None else data
        return digest_draw(io.BytesIO(raw), 'demo', len(self.ids), sha256(raw).hexdigest(),
                           size=4, **kwargs)

    def test_frozen_sha_draw(self):
        self.assertEqual(self.rerank(), self.rows([0, 2, 6, 9]))
        self.assertEqual(self.rerank(verified_skips=self.rows([2])), self.rows([0, 6, 7, 9]))
        self.assertEqual(self.rerank(verified_skips=self.rows(self.rank[:8])), self.rows([1, 4]))

    def test_exclusions_only_in_rank_prefix(self):
        for skipped in (['foreign'], self.rows([1]), self.rows([2, 2])):
            with self.subTest(skipped=skipped), self.assertRaises(ValueError):
                self.rerank(verified_skips=skipped)

    def test_reject_noncanonical_and_underfilled(self):
        canonical = ''.join(i + '\n' for i in self.ids).encode()
        for bad in (canonical[:-1], canonical.replace(b'\n', b'\r\n'),
                    canonical.replace(b'act\tb', b'act\ta'), canonical.replace(b'act\tb', b'z'),
                    canonical[6:], canonical.replace(b'act\tb', b''), canonical + b'z\n'):
            with self.subTest(inventory=bad), self.assertRaises(ValueError):
                self.rerank(bad)
        with self.assertRaises(ValueError):
            digest_draw(io.BytesIO(canonical), 'demo', len(self.ids), '0' * 64)

    def test_position_draw_distinct_from_digest(self):
        self.assertEqual(index_draw(self.ids, 20261215, size=4), self.rows([5, 1, 7, 2]))
        self.assertEqual(index_draw(self.ids, 20261215), self.ids)
        for bad in ([], self.ids + self.ids[-1:], self.ids[::-1]):
            with self.subTest(ids=bad), self.assertRaises(ValueError):
                index_draw(bad, 1)
