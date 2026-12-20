"""Run against pinned dev output; absence is not a pass."""
import os
from pathlib import Path
import pytest


@pytest.mark.parametrize('family,check', [('land-act','C04_keys'), ('repo-act','C08_index')])
def test_dev_shard(family, check):
    from glcv import bundle, checks
    p = Path(os.environ.get('GLC_TEST_STORE','/data/lint/ast-store')) / ('glc-f-'+family) / 'dev' / 's00'
    for d in [*reversed(p.parents),p,p/'tables',p/'blobs']:
        if (d/'SEALED.md').exists():
            pytest.skip('restricted')
    if not (p/'manifest.json').is_file():
        pytest.skip('dev shard unavailable')
    b = bundle.Bundle.load(p)
    results, _ = checks.run_all(b)
    r = next(r for r in results if r['check']==check)
    assert b.rows('tree') and r['den'] and r['ok'], r
