"""Table 16: parallel forms have one first form; pinpoints are source spans."""
from fixtures.synth import build
from glcv import checks
import pytest

@pytest.mark.parametrize('case',['untyped','overlap','ambiguous','short','pinpoint','contradiction','control'])
def test_parallel(case):
    b=build(); x,_,j,k=b.rows('reference')
    if case=='untyped':
        k.pop('cited_as'); k['parallel_of']='absent'
    elif case=='overlap':
        k['span']=[j['span'][0],j['span'][1]+1,j['span'][2]]
    elif case=='ambiguous':
        x['ref_id']=j['ref_id']
    elif case=='short':
        k['span']=k['span'][:1]
    elif case=='pinpoint':
        k['pinpoint_raw']=['missing-text',0,1]
    elif case=='contradiction':
        for r in (j,k):
            r['target_decision']=b.rows('decision')[0]['decision_id']
    reports=checks.run_all(b)[0]
    assert 'check raised:' not in str(reports)
    assert all(r['ok'] for r in reports)==(case=='control')
