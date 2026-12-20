"""A re-frozen manifest must not depend on the run clock or folder."""
import gzip
import hashlib
import json

from compiler.frontends.gazette import scope


def test_frozen_scope_reproducible(tmp_path):
    source = tmp_path / 'source'
    source.mkdir()
    sample = '4\t2:xy\titem1\ttext\t1\t\n4\t2:zz\tskip\tother\t1\t\n'
    raw = gzip.compress(sample.encode(), mtime=0)
    (source / 'FILES.tsv.gz').write_bytes(raw)
    (source / 'UNITS.json').write_text(json.dumps({
        'units': [{'unit': '2:xy'}, {'unit': '2:zz'}],
        'files_sha256': hashlib.sha256(raw).hexdigest(), 'shards': 5,
    }))
    results = []
    for name in ('first', 'again'):
        out = tmp_path / name
        info = scope.rescope(source, out, {'2:zz': 'outside scope'})
        data = (out / 'FILES.tsv.gz').read_bytes()
        assert gzip.decompress(data) == b'0\t2:xy\titem1\ttext\t1\t\n'
        assert data[4:8] == bytes(4)
        assert info['files_sha256'] == hashlib.sha256(data).hexdigest()
        results.append(data)
    assert results[0] == results[1]
