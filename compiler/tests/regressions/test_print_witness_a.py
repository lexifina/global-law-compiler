"""Operational witnesses 10192–95. GLC_PRINT_ROOT may point at staged shards."""
import gzip
import hashlib
import json
import os
from pathlib import Path
import tarfile

import pytest


@pytest.mark.parametrize('job,prefix,x,expected', [
    ('f-land-act', 'd1f2b576', 3570, 'Artikel 6'),
    ('f-land-act', '331a1bef', 623, 'Artikel 1'),
    ('f-land-act', '331a1bef', 5131, 'Artikel 8'),
    ('f-land-act', '331a1bef', 5907, 'Artikel 9'),
    ('f-land-prov', 'a9708929', 0, 'SECTION 1'),
    ('f-repo-prov', 'f6de9e0d', 0, 'Article'),
    ('p8-pdf', '9288d536', 0, 'DOCUMENT INFORMATION'),
])
def test_print_witness(job, prefix, x, expected):
    if not os.getenv("GLC_PRINT_ROOT"):
        pytest.skip("historical snapshot: explicitly set GLC_PRINT_ROOT to replay")
    base = Path(os.getenv('GLC_PRINT_ROOT', '/data/lint/ast-store'))
    p = base / ('glc-' + job) / 'gen1' / 's00'
    for d in (base, p.parent.parent, p.parent, p, p/'tables', p/'blobs'):
        if d.is_symlink() or (d/'SEALED.md').exists() or not d.is_dir():
            pytest.skip('needs open original shard')
    table = p/'tables/node.jsonl'
    packed = not table.exists()
    with (gzip.open(str(table)+'.gz','rb') if packed else table.open('rb')) as rows:
        for line in rows:
            if prefix.encode() not in line:
                continue
            r = json.loads(line)
            if r['kind'] not in {'paragraph','provision','furniture','note'}:
                continue
            seg = next((s for s in r['segments'] if s[0].startswith(prefix) and s[1] == x), None)
            if seg:
                break
        else:
            pytest.skip('witness not in generation')
    h, _, y = seg[:3]
    if packed:
        with tarfile.open(p/'blobs/blobs.tar.gz','r|gz') as arch:
            raw = arch.extractfile(next(m for m in arch if Path(m.name).name == h)).read()
    else:
        raw = (p/'blobs'/h).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == h
    assert expected in raw[x:y].decode()[:60]
    if job == 'p8-pdf':
        assert r['kind'] in {'furniture','note'}
    else:
        assert r.get('label_raw') and r['label_source'] != 'counted', (prefix, r['node_key'])
