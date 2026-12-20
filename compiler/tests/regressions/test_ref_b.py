"""Second-pass identity and typed reference mutations on synthetic rows."""
import pytest
from fixtures.synth import build
from glcv import checks

@pytest.mark.parametrize('case',['prefix','cited_only','misdirect','phantom','bad_mode'])
def test_binding(case):
    b=build();d=b.rows('decision')[0];_,act,jud,par=b.rows('reference')
    if case=='prefix':
        d['official_ids'][0][1]=d['official_ids'][0][1][:-1]
    elif case=='cited_only':
        d['official_ids'][0][1]='ECLI:EE:RK:2019:3.2.1.1.19'
    elif case=='misdirect':
        for r in (jud,par):
            r.pop('explanation')
            r.update(resolution='resolved',target_decision=d['decision_id'])
    elif case=='phantom':
        act.update(resolution='resolved',target_instrument=None,target_decision='missing-id')
    else:
        act.update(temporal_mode='typo')
    assert any(not r['ok'] for r in checks.run_all(b)[0]),case
