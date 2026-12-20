"""B1.5: a reference-profile occurrence alone is not a core binding."""
import json
import os
from pathlib import Path

import pytest


def test_eu_sample_root():
    if not os.getenv("GLC_TEST_STORE"):
        pytest.skip("historical snapshot: explicitly set GLC_TEST_STORE to replay")
    node_key = pytest.importorskip('compiler.ids.keys').node_key
    root = Path(os.getenv('GLC_TEST_STORE', '/data/lint/ast-store'))
    path = root / 'glc-p3-eu' / 'b1'
    for d in (root, path.parent, path, path / 's00', path / 's00/tables'):
        if (d / 'SEALED.md').exists():
            pytest.skip('restricted')
    if not (path / 'bundle.json').is_file():
        pytest.skip('sample not published')
    with (path / 's00/tables/node.jsonl').open() as f:
        r = next(x for x in map(json.loads, f) if x['parent_key'] is None)
    tree, actual = r['tree_id'], r['node_key']
    if (path / 'tree_keys.jsonl').exists():
        with (path / 'tree_keys.jsonl').open() as f:
            tree = next(x['t'] for x in map(json.loads, f) if x['tree_id'] == tree)
    if (path / 'keys.jsonl').exists():
        with (path / 'keys.jsonl').open() as f:
            actual = next(x['n'] for x in map(json.loads, f) if x['node_key'] == actual)
    assert actual == node_key(tree, [])
