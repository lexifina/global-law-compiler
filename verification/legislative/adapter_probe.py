"""Transport diagnostics only. Run with the pinned adapter and team reader.

No archive extraction here; the adapter is only given trusted input or our
own synthetic fixtures. Live comparison needs a trusted copy of a shard.
"""
from hashlib import sha256
from pathlib import Path
import gzip
import io
import json
import sys
import tarfile
from tempfile import TemporaryDirectory
import unittest

from compiler.frontends.repo_prov import pack
from glcv.bundle import Bundle


def sha(data):
    return sha256(data).hexdigest()


def case(path, mutation):
    (path / 'manifest.json').write_bytes(b'{}')
    (path / 'tables').mkdir()
    (path / 'blobs').mkdir()
    marker = path / 'PACKED.json'
    table = path / 'tables/node.jsonl'
    raw = ('{"v":"x\u2028y\u2029z\u0085!"}\n{"v":2}\n').encode()
    table.write_bytes(raw)
    (path / 'blobs' / sha(raw)).write_bytes(raw)
    before = Bundle.load(path)
    record = pack.pack(path, before.digest())
    t = record['tables'][table.name]
    if mutation == 'absent':
        marker.unlink()
    elif mutation == 'truncated':
        marker.write_bytes(b'{')
    elif mutation == 'extra_table':
        (table.parent / 'extra.jsonl.gz').write_bytes(gzip.compress(b'{}\n'))
    elif mutation == 'mixed_table':
        table.write_bytes(raw)
    elif mutation == 'format':
        record['format'] = 'unknown'
    elif mutation == 'bad_digest':
        record['bundle_digest'] = '0'*64
    elif mutation == 'count':
        record['blobs']['count'] += 1
    elif mutation == 'blob_gzip':
        record['blobs']['gz_sha256'] = '0'*64
    elif mutation == 'table_gzip':
        t['gz_sha256'] = '0'*64
    elif mutation == 'table_hash':
        t['sha256'] = '0'*64
    elif mutation == 'table_bytes':
        t['bytes'] += 1
    elif mutation != 'valid':
        raise ValueError(mutation)
    if mutation not in ('absent', 'truncated'):
        marker.write_bytes(json.dumps(record).encode())
    return before


class Transport(unittest.TestCase):
    def test_valid(self):
        with TemporaryDirectory() as tmp:
            src = Path(tmp)
            b = case(src, 'valid')
            self.assertEqual(pack.check(src), [])
            pack.unpack(src, src / 'out')
            for actual in (pack.load(src), Bundle.load(src / 'out')):
                self.assertEqual(b.tables, actual.tables)
                self.assertEqual(b.blobs, actual.blobs)
                self.assertEqual(b.digest(), actual.digest())

    def test_reject(self):
        for mutation in ('absent', 'truncated', 'format', 'bad_digest', 'count',
                         'extra_table', 'table_hash', 'table_gzip', 'table_bytes',
                         'blob_gzip', 'mixed_table'):
            with TemporaryDirectory() as tmp:
                src = Path(tmp)
                case(src, mutation)
                result = {'mutation': mutation}
                dest = src / 'out'
                for key, operation in [('check', lambda: pack.check(src)), ('load', lambda: pack.load(src)),
                                       ('unpack', lambda: pack.unpack(src, dest))]:
                    try:
                        answer = operation()
                        result[key] = 'errors' if key == 'check' and answer else 'accepted'
                    except Exception as exc:
                        result[key] = type(exc).__name__
                    with self.subTest(mutation=mutation, operation=key):
                        self.assertIn(result[key], ['errors', 'ValueError'])
                        if key == 'unpack':
                            self.assertFalse((dest / 'manifest.json').exists())
                if (dest / 'manifest.json').exists():
                    result['read_back_rows'] = sum(map(len, Bundle.load(dest).tables.values()))
                print(json.dumps(result, sort_keys=True))


def compare(src):
    """Valid trusted packed input: compare all files, not a sample of rows."""
    if not __debug__:
        raise RuntimeError('assertions required')
    marker = (src / 'PACKED.json').read_bytes()
    meta = json.loads(marker)
    assert meta['format'] == 'repo_prov.pack/1'
    result = dict(marker=sha(marker), tables={}, blobs=0, blob_bytes=0)
    with TemporaryDirectory() as tmp:
        dest = Path(tmp) / 'plain'
        pack.unpack(src, dest)
        for name in ('manifest.json', 'stats.jsonl'):
            data = (src / name).read_bytes()
            assert data == (dest / name).read_bytes()
            result[name] = sha(data)
        expected = set(meta['tables'])
        assert set(f.name for f in (src / 'tables').iterdir()) == {x+'.gz' for x in expected}
        assert set(f.name for f in (dest / 'tables').iterdir()) == expected
        for name, rec in meta['tables'].items():
            data = (src / 'tables' / (name + '.gz')).read_bytes()
            assert sha(data) == rec['gz_sha256']
            raw = gzip.decompress(data)
            assert sha(raw) == rec['sha256'] and len(raw) == rec['bytes']
            assert raw == (dest / 'tables' / name).read_bytes()
            n = sum(bool(x) for x in raw.split(b'\n'))
            result['tables'][name] = [sha(raw), len(raw), n]
        assert [p.name for p in (src / 'blobs').iterdir()] == ['blobs.tar.gz']
        data = (src / 'blobs/blobs.tar.gz').read_bytes()
        assert sha(data) == meta['blobs']['gz_sha256']
        names = set()
        with tarfile.open(fileobj=io.BytesIO(data), mode='r:gz') as f:
            for m in f:
                assert m.isfile() and m.name not in names
                names.add(m.name)
                value = f.extractfile(m).read()
                assert sha(value) == m.name and len(value) == m.size
                assert value == (dest / 'blobs' / m.name).read_bytes()
                result['blob_bytes'] += len(value)
        assert set(p.name for p in (dest / 'blobs').iterdir()) == names
        assert len(names) == meta['blobs']['count']
        result['blobs'] = len(names)
        assert not pack.check(src)
        plain = Bundle.load(dest)
        loaded = pack.load(src)
        assert plain.digest() == loaded.digest() == meta['bundle_digest']
        assert plain.tables == loaded.tables and plain.blobs == loaded.blobs
        result['bundle_digest'] = plain.digest()
        assert all(len(plain.rows(k[:-6])) == v[2] for k, v in result['tables'].items())
    return result


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == '--compare':
        print(json.dumps(compare(Path(sys.argv[2])), sort_keys=True))
    else:
        unittest.main()
