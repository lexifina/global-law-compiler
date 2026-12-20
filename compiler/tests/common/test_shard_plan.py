"""Selection must match a direct per-shard filter, including absent groups."""
import gzip
import hashlib
import io
import unittest

from frontends.common.shard_plan import iter_groups, verified_groups


def decode(fields):
    return fields[1], int(fields[2]) if fields[2] else None, fields[3]


class Selection(unittest.TestCase):
    lines = ['0\t文\t\t\n', '0\tu\t4\tR\n', '2\tx\t5\tA\n', '4\ty\t6\tB']

    def test_all_subsets(self):
        for mask in range(64):
            with self.subTest(mask=mask):
                ids = [i for i in range(6) if mask & (1 << i)]
                expected = [(i, [decode(row.rstrip('\n').split('\t')) for row in self.lines
                                  if int(row.split('\t')[0]) == i]) for i in ids]
                self.assertEqual(list(iter_groups(iter(self.lines), iter(ids), decode)), expected)

    def test_preserves_cr_and_skips_unselected_fields(self):
        stream = ['1\tignored\n', '2\ta\t\t\r\n']
        self.assertEqual(list(iter_groups(stream, [2], decode)), [(2, [('a', None, '\r')])])

    def test_empty_source(self):
        self.assertEqual(list(iter_groups([], [2, 9], decode)), [(2, []), (9, [])])

    def test_malformed(self):
        for ids in ([True], [-1], [0, 0], [2, 1], ['2']):
            with self.subTest(ids=ids), self.assertRaises(ValueError):
                list(iter_groups(self.lines, ids, decode))
        for tail in ('-2\tbad', '3\tout-of-order', '\n', '+5', '５'):
            with self.subTest(tail=tail), self.assertRaises(ValueError):
                list(iter_groups(self.lines + [tail], [0], decode))
        with self.assertRaises(IndexError):
            list(iter_groups(['1\tbad'], [1], decode))

    def test_streaming(self):
        def stream():
            yield from self.lines[:3]
            raise RuntimeError('end')
        groups = iter_groups(stream(), [0], decode)
        self.assertEqual(len(next(groups)[1]), 2)
        with self.assertRaises(RuntimeError):
            next(groups)

    def test_verified(self):
        data = gzip.compress(''.join(self.lines).encode(), mtime=0)
        digest = hashlib.sha256(data).hexdigest()
        f = io.BytesIO(data)
        self.assertEqual(list(verified_groups(f, digest, [4], decode)), [(4, [('y', 6, 'B')])])
        self.assertFalse(f.closed)
        for wrong in ('', '0'*64, digest[:63]):
            with self.subTest(wrong=wrong), self.assertRaises(ValueError):
                next(verified_groups(io.BytesIO(data), wrong, [0], decode))

    def test_truncated_gzip(self):
        data = gzip.compress(b'0\tx\t3\ty\n')[:-4]
        with self.assertRaises(EOFError):
            list(verified_groups(io.BytesIO(data), hashlib.sha256(data).hexdigest(), [0], decode))


class Parity(unittest.TestCase):
    def test_order_bytes_digest_and_decoding(self):
        # Reference: independent direct filter of the original decompressed plan.
        raw = ('00\tu\t文\tpath\t\t\t5\tt\t0\r\n'
               '0\tv\tb\tp\t1\turl\t7\t\t2\n'
               '0\tv\tb\tp\t1\turl\t7\t\t2\n'
               '2\tw\tc\tpath\t0\t\t6\t\t3\r\n'
               '4\tx\td\tpath\t9\t\t4\t\t1').encode()
        packed = gzip.compress(raw, mtime=0)
        ids = [0, 1, 2, 4, 8]
        expected = hashlib.sha256(packed).hexdigest()
        for newline in (None, '\n'):
            def run(decoder):
                return list(verified_groups(io.BytesIO(packed), expected, ids,
                                            decoder, newline=newline))

            with self.subTest(newline=newline):
                lines = gzip.open(io.BytesIO(packed), 'rt', encoding='utf-8', newline=newline)
                with lines:
                    source = list(lines)
                groups = [(i, [s.removesuffix('\n').encode() for s in source
                               if int(s.partition('\t')[0]) == i]) for i in ids]
                result = run(lambda p: '\t'.join(p).encode())
                self.assertEqual(result, groups)
                # Length-prefix every record so concatenation cannot hide different splits.
                def digest(batch):
                    h = hashlib.sha256()
                    for i, rows in batch:
                        h.update(i.to_bytes(8, 'big') + len(rows).to_bytes(8, 'big'))
                        for row in rows:
                            h.update(len(row).to_bytes(8, 'big') + row)
                    return h.digest()
                self.assertEqual(digest(result), digest(groups))
                self.assertNotEqual(digest(result[::-1]), digest(groups))
                self.assertEqual(run(lambda p: (p[2], int(p[4]) if p[4] else None,
                                                int(p[6]), p[7] or None)),
                                 [(0, [('文', None, 5, 't'), ('b', 1, 7, None), ('b', 1, 7, None)]),
                                  (1, []), (2, [('c', 0, 6, None)]), (4, [('d', 9, 4, None)]), (8, [])])

    def test_bad_selected_payloads_and_bad_tail(self):
        for data, error in [(b'0\tx\tbad\t\n', ValueError), (b'0\tx\n', IndexError),
                            (b'0\t\xff\t1\t\n', UnicodeDecodeError),
                            (b'0\tx\t1\t\n8\t\n5\t\n', ValueError)]:
            with self.subTest(data=data), self.assertRaises(error):
                packed = gzip.compress(data, mtime=0)
                list(verified_groups(io.BytesIO(packed), hashlib.sha256(packed).hexdigest(),
                                     [0], decode))

    def test_no_decode_before_digest_check(self):
        calls = []
        packed = gzip.compress(b'0\ta\t\t\n', mtime=0)
        with self.assertRaises(ValueError):
            list(verified_groups(io.BytesIO(packed), '0'*64, [0], calls.append))
        self.assertEqual(calls, [])
