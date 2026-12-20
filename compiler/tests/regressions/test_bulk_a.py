"""Recheck the family outputs with nonempty denominators."""
import os
from pathlib import Path
import pytest


@pytest.mark.parametrize('family,shard,check', [
    ('land-prov-2','s07','C03_sibling_overlap'),
    ('gazette','s00','C08_index'),
    ('repo-act','s00','C08_index'),
    ('land-prov','s101','C08_index'),
    ('land-act','s01','C08_index'),
    ('land-act','s63','C08_index'),
    ('land-prov-2','s49','C01_acquisition'),
])
def test_gen1_shard(family, shard, check):
    if family == "land-prov-2" and shard == "s49" and not os.getenv("GLC_TEST_STORE"):
        pytest.skip("historical snapshot: explicitly set GLC_TEST_STORE to replay")
    from glcv import bundle, checks
    p = Path(os.environ.get('GLC_TEST_STORE','/data/lint/ast-store')) / ('glc-f-'+family) / 'gen1' / shard
    for d in [*reversed(p.parents),p,p/'tables',p/'blobs']:
        if (d/'SEALED.md').exists():
            pytest.skip('restricted')
    if not (p/'manifest.json').is_file():
        pytest.skip('gen1 shard unavailable')
    b = bundle.Bundle.load(p)
    idx = checks.Index(b)
    fn = getattr(checks, check.lower())
    r = fn(idx)
    assert b.rows('tree') and r['den'] and r['ok'], r


def check_colon_labels(rows, blobs):
    import re
    for n in rows:
        if n['kind'] != 'provision' or not n.get('label_raw'):
            continue
        h, x, y, *_ = n['segments'][0]
        v = blobs[h][x:y].decode()
        m = re.match(r'(?i)Artikel ([0-9]+:[0-9]+[a-z]?)(?=\s)', v)
        if m:
            assert n['label_raw'].startswith(m.group()), (m.group(), n['label_raw'])
            path = n.get('ext', {}).get('path')
            if path:
                assert m[1] in str(path), (m[1], path)


def test_dutch_compound_label():
    if not os.getenv("GLC_TEST_STORE"):
        pytest.skip("historical snapshot: explicitly set GLC_TEST_STORE to replay")
    from glcv import bundle
    p = Path(os.environ.get('GLC_TEST_STORE','/data/lint/ast-store')) / 'glc-f-land-act/gen1/s00'
    for d in [*reversed(p.parents),p,p/'tables',p/'blobs']:
        if (d/'SEALED.md').exists():
            pytest.skip('restricted')
    if not (p/'manifest.json').is_file():
        pytest.skip('gen1 shard unavailable')
    b = bundle.Bundle.load(p)
    assert any(n['kind']=='provision' for n in b.rows('node'))
    check_colon_labels(b.rows('node'), b.blobs)
