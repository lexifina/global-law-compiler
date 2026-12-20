"""Optional receipt check for the frozen local-council instruments."""
import os
from pathlib import Path
import json
import pytest
from hashlib import sha256


@pytest.mark.parametrize('key,offset,mark', [
    ('a0fe07ae0bc25cec157f4cbff6c17eca6c37eedad72b163e85250813fef3d32f', 657, 'T.C'),
    ('38c1bba2291f0df7ed3e9a080b63b66ab795c08d759cc65d60a962de92e21b41', 0, 'MECLİS KARARI'),
])
def test_separate_report_heading(key, offset, mark):
    if not os.getenv('TR_1D9CC738_SHARD'):
        pytest.skip('requires frozen historical shard')
    d = Path(os.environ['TR_1D9CC738_SHARD']).absolute()
    for p in [*reversed(d.parents), d, d/'tables', d/'blobs']:
        assert p.is_dir() and not p.is_symlink() and not (p/'SEALED.md').exists()
    f = d/'tables/node.jsonl'
    assert not f.is_symlink()
    with f.open('rb') as stream:
        n = next(json.loads(x) for x in stream if ('n:'+key).encode() in x and json.loads(x)['node_key']=='n:'+key)
    assert n['kind'] == 'provision'
    h = n['segments'][0][0]
    f = d/'blobs'/h
    assert f.parent == d/'blobs' and not f.is_symlink()
    raw = f.read_bytes()
    assert sha256(raw).hexdigest() == h and raw[offset:].startswith(mark.encode())
    if any(t == h and a <= offset < z for t,a,z,*_ in n['segments']):
        pytest.xfail('FLAG-10360 historical receipt')
    assert not any(t == h and a <= offset < z for t,a,z,*_ in n['segments'])
