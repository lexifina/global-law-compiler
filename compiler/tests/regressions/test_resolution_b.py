"""Table 16 scope, address and time controls against an in-memory corpus."""
import pytest
from fixtures.synth import build
from glcv import checks

HELD = 'w:ee/seadus-1'
MISSING = 'w:ee/other'

@pytest.mark.parametrize('patch,ok',[
    (dict(target_instrument=MISSING),True),
    (dict(target_instrument=HELD),False),
    (dict(target_instrument=MISSING,resolution='not_found',target_path='#par:49',
          explanation='part absent'),False),
    (dict(target_instrument=HELD,resolution='withdrawn'),False),
    (dict(target_path='#par:49',range_end='#par:52'),True),
    (dict(target_path='#par:49',range_end='o:wrong'),False),
    (dict(target_path='o:wrong'),False),
    (dict(temporal_mode='static',static_date='2024-02-29'),True),
    (dict(temporal_mode='static',static_date='2023-02-29'),False),
    (dict(static_date='2024-02-29'),False),
])
def test_resolution(patch,ok):
    b=build()
    b.rows('reference')[0].update(patch)
    rows=checks.run_all(b)[0]
    assert not any('check raised:' in str(r) for r in rows)
    assert all(r['ok'] for r in rows)==ok
