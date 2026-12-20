"""Batch selector integration tests. No corpus or production output.

Use compiler/ from the candidate on the import path, and a pins/ directory
of exact run.py bytes named <module>.<commit>. Execute only rows_of.
"""
import ast
import gzip
import hashlib
import io
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from frontends.common.shard_plan import verified_groups


PINS = {
    'landact': '70b0ebdc2d263364782a4708580ac23ad7008f25',
    'landprov': '275b161de585953f3ab639b5bf0f162f530b27e0',  # two lanes
    'gazette': '53847c8a9d318597454696b84cd82bb0ef30ab74',
    'repoact': 'd06870e338320f4dc004bc0310ff46f97a75ff62',
    'repo_prov': '766e34ec9dc98c76e72bf4f694a5caa97445b9f9',
}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def frame(groups):
    data = io.BytesIO()
    for key, rows in groups:
        for n in (key, len(rows)):
            data.write(n.to_bytes(8, 'big'))
        for row in rows:
            data.write(len(row).to_bytes(8, 'big'))
            data.write(row)
    return sha(data.getvalue())


def read_pin(module):
    path = Path('pins') / (module + '.' + PINS[module])
    source = path.read_bytes()
    tree = ast.parse(source)
    fn, = [f for f in tree.body if isinstance(f, ast.FunctionDef) and f.name == 'rows_of']
    space = {'os': os, 'gzip': gzip}
    exec(compile(ast.Module(body=[fn], type_ignores=[]), str(path), 'exec'), space)
    return space['rows_of'], sha(source)


def decode(module):
    def convert(fields):
        unit, act, path, count, url = fields[1:6]
        amount = int(count) if count else None
        if module == 'landprov':
            return dict(unit=unit, act_id=act, corpus_path=path, stated=amount,
                        official_url=url or None, files=int(fields[6]), title=fields[7] or None,
                        stated_pre=int((fields[8:] or [''])[0] or 0))
        result = unit, act, path, amount, url
        if module.startswith('repo'):
            result += (fields[6],)
        return result
    return convert


def sample(module, newline):
    endings = [b'\n', b'\r\n'] if newline else [b'\r', b'\r\n', b'\n']
    lines = []
    want = list(range(26))
    expected = {i: [] for i in want}
    for i in (1, 2, 4, 5, 8, 11, 13, 14, 19, 21, 22, 24):
        for j in range(127):
            k = j // 2  # duplicate payloads; retain multiplicity
            fields = [f'{i:03}', '文', f'{i}/e\u0301{k}', 'x\u2028y\u0085z',
                      str(k) if k % 3 else '', 'url' if k % 5 else '']
            if module == 'landprov':
                fields.extend(['5', '文' if k % 2 else ''])
                if k % 4:
                    fields.append('7' if k % 2 else '')
            if module.startswith('repo'):
                fields.append('fr\rB' if newline else 'id')
            raw = '\t'.join(fields).encode()
            end = b'' if (i, j) == (24, 126) else endings[j % len(endings)]
            lines.append(raw + end)
            expected[i].append(raw + (b'\r' if newline and end == b'\r\n' else b''))
    # Split inside a multibyte character between gzip members.
    source = b''.join(lines)
    stream = gzip.compress(source[:5], mtime=0) + gzip.compress(source[5:], mtime=0)
    return want, stream, list(expected.items())


class Probe(unittest.TestCase):
    def test_pins(self):
        for name in PINS:
            with self.subTest(name=name), TemporaryDirectory() as tmp:
                baseline, run_sha = read_pin(name)
                policy = '\n' if name == 'repo_prov' else None
                ids, data, wanted = sample(name, policy)
                (Path(tmp) / 'FILES.tsv.gz').write_bytes(data)
                before = [(n, list(baseline(tmp, n))) for n in ids]
                src = io.BytesIO(data)
                src.seek(9)
                actual = list(verified_groups(src, sha(data), iter(ids),
                                             lambda p: '\t'.join(p).encode(), newline=policy))
                decoded = list(verified_groups(src, sha(data), ids, decode(name), newline=policy))
                self.assertFalse(src.closed)
                self.assertEqual(wanted, actual)
                self.assertEqual(frame(wanted), frame(actual))
                self.assertEqual(before, decoded)
                self.assertEqual([len(r) for k, r in wanted], [len(r) for k, r in decoded])
                self.assertEqual(14, sum(not r for k, r in decoded))
                self.assertEqual(1524, sum(len(r) for k, r in decoded))
                print(json.dumps(dict(module=name, commit=PINS[name], run=run_sha,
                                      compressed=sha(data), frame=frame(actual), groups=len(ids),
                                      decoded=sha(json.dumps(decoded, sort_keys=True).encode()),
                                      rows=1524, absent=14, newline=policy)))

    def test_digest_before_yield(self):
        clean = gzip.compress(b'0\ta\n1\tb\n', mtime=0)
        alt = gzip.compress(gzip.decompress(clean), mtime=5)
        for bad in (sha(alt), sha(clean).upper(), sha(clean)[:63], sha(gzip.decompress(clean))):
            with self.subTest(bad=bad), self.assertRaisesRegex(ValueError, 'SHA-256'):
                next(verified_groups(io.BytesIO(clean), bad, [0], lambda p: self.fail()))

    def test_late_tail(self):
        head = gzip.compress(b'0\tA\n' + 9000 * b'4\tB\n', mtime=0)
        valid = gzip.compress(b'9\tD\n', mtime=0)
        for tail, exc in [(gzip.compress(x), ValueError) for x in
                          (b'3\tC', b'\n', b'+7\tC', '７\tC'.encode(), b'9x\tX')] + [
                              (valid[:-2], EOFError),
                              (valid[:-8] + b'\0' * 8, gzip.BadGzipFile),
                              (gzip.compress(b'7\t\xff'), UnicodeDecodeError)]:
            for policy in (None, '\n'):
                with self.subTest(tail=tail, policy=policy):
                    stream = head + tail
                    it = verified_groups(io.BytesIO(stream), sha(stream), [0], tuple, newline=policy)
                    self.assertEqual((0, [('0', 'A')]), next(it))
                    with self.assertRaises(exc):
                        list(it)

    def test_selection_boundary(self):
        # No payload validation is promised on unrequested IDs. The group
        # decoder, not this selector, is responsible for malformed fields.
        data = gzip.compress(b'0\t2\n1\tbad\n')
        for policy in (None, '\n'):
            def groups(ids):
                return list(verified_groups(io.BytesIO(data), sha(data), ids,
                                            lambda p: int(p[1]), newline=policy))
            self.assertEqual([(0, [2]), (2, [])], groups([0, 2]))
            with self.assertRaises(ValueError):
                groups([0, 1])


if __name__ == '__main__':
    unittest.main()
