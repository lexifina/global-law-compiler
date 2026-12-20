"""Require observed production rows, not merely a green manifest."""
import os
from pathlib import Path
import pytest


@pytest.mark.parametrize('path,check', [
    ('p1-uk/latest/s00', 'c01_acquisition'),
    ('p1-uk/latest/s00', 'c02_roles'),
    ('p2-ee/gen1', 'c02_roles'),
    ('p5-jp/gen1/s00', 'c02_roles'),
    ('p4-pl/gen1/s14', 'c02_roles'),
    ('f-gazette/gen1/s100', 'c01_acquisition'),
    ('f-land-act/dev/s00', 'c01_acquisition'),
    ('f-gazette/gen1/s16', 'c03_sibling_overlap'),
])
def test_legislation_rows(path, check):
    if path in ("p4-pl/gen1/s14", "f-land-act/dev/s00") and not os.getenv("GLC_TEST_STORE"):
        pytest.skip("historical snapshot: explicitly set GLC_TEST_STORE to replay")
    from glcv import bundle, checks
    root = Path(os.getenv('GLC_TEST_STORE', '/data/lint/ast-store'))
    p = root / ('glc-' + path)
    for d in [*reversed(p.parents), p, p/'tables', p/'blobs']:
        if d.is_symlink() or (d/'SEALED.md').exists():
            pytest.skip('restricted')
    if 'latest' in path:
        # Retiring a generation must not turn a red control into a skip.
        parent = p.parent.parent
        for gen in sorted(parent.glob('gen[0-9]*'),
                          key=lambda d: int(d.name[3:]) if d.name[3:].isdigit() else -1,
                          reverse=True):
            if not gen.name[3:].isdigit():
                continue
            candidate = gen / p.name
            if any(d.is_symlink() or (d/'SEALED.md').exists() for d in
                   [gen, candidate, candidate/'tables', candidate/'blobs']):
                continue
            if (candidate/'manifest.json').is_file():
                p = candidate
                break
    if not (p/'manifest.json').is_file():
        pytest.skip('snapshot not mounted')
    b = bundle.Bundle.load(p)
    r = getattr(checks, check)(checks.Index(b))
    assert b.rows('tree') and r['den'] > 0 and r['ok'], r


def test_eu_container_roles():
    """Check first contiguous instrument without loading the multi-GB shard."""
    import json
    from glcv import bundle, checks
    root = Path(os.getenv("GLC_TEST_STORE", "/data/lint/ast-store"))
    p = root / "glc-p3-eu/gen1/s00"
    nodes = p / "tables/node.jsonl"
    for d in [*reversed(nodes.parents), nodes, p / "blobs"]:
        if d.is_symlink() or (d / "SEALED.md").exists():
            pytest.skip("restricted")
    if not nodes.is_file():
        pytest.skip("snapshot not mounted")
    rows = []
    with nodes.open("rb") as f:
        for line in f:
            row = json.loads(line)
            if rows and rows[0]["tree_id"] != row["tree_id"]:
                break
            rows.append(row)
    blobs = {}
    for h in {s[0] for n in rows for s in n["segments"]}:
        assert len(h) == 64 and set(h) <= set("0123456789abcdef")
        path = p / "blobs" / h
        assert not path.is_symlink()
        blobs[h] = path.read_bytes()
    b = bundle.Bundle(tables={"node": rows}, blobs=blobs)
    r = checks.c02_roles(checks.Index(b))
    assert r["den"] > 0 and r["ok"], r
