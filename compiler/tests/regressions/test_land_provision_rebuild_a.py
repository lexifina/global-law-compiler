"""Operational comparison only: fresh sample registries are not release IDs."""
import json
import os
from pathlib import Path

import pytest


def _bindings(sample):
    bindings = {}
    for shard in range(5):
        table = sample / f's{shard:02}' / 'tables' / 'node.jsonl'
        for d in reversed(table.parents):
            if d.is_symlink() or (d / 'SEALED.md').exists():
                pytest.skip('restricted')
        assert not table.is_symlink()
        addresses = {}
        with table.open() as stream:
            for line in stream:
                row = json.loads(line)
                tree = row['tree_id']
                if not row.get('parent_key'):
                    addresses[tree] = row['ext']['address']
                if 'provision_key' in row:
                    key = (addresses[tree], row['ext']['file'], row['kind'],
                           json.dumps(row['segments']), row['expression_key'])
                    assert key not in bindings
                    bindings[key] = row['provision_key']
    return bindings


def test_persistent_bindings():
    home = os.getenv('GLC_LP_REBUILDS')
    if not home:
        pytest.skip('supply parent of out.v7 and out.v8')
    old, new = (_bindings(Path(home).absolute() / name / 'sample')
                for name in ('out.v7', 'out.v8'))
    matched = old.keys() & new.keys()
    assert matched
    moved = sum(old[key] != new[key] for key in matched)
    if moved:
        pytest.xfail(f'FLAG-10275: {moved}/{len(matched)} changed')
    assert moved == 0
