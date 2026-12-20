"""B1.5: repeatability alone does not show occurrence keys are distinct."""
import json
import os
from pathlib import Path

import pytest


def test_ee_sample_occurrence_bijection():
    if not os.getenv("GLC_TEST_STORE"):
        pytest.skip("historical snapshot: explicitly set GLC_TEST_STORE to replay")
    root = Path(os.getenv('GLC_TEST_STORE', '/data/lint/ast-store'))
    path = root / 'glc-p2-ee' / 'b1'
    for d in (root, path.parent, path, path / 'trees', path / 'trees/tables'):
        if (d / 'SEALED.md').exists():
            pytest.skip('restricted')
    if not (path / 'bundle.json').is_file():
        pytest.skip('sample not published')
    with (path / 'trees/tables/node.jsonl').open() as f:
        local = [json.loads(line)['node_key'] for line in f]
    with (path / 'keys.jsonl').open() as f:
        links = [json.loads(line) for line in f]
    assert local and len(set(local)) == len(local) == len(links)
    assert set(local) == {link['node_key'] for link in links}
    assert len({link['n'] for link in links}) == len(local)
