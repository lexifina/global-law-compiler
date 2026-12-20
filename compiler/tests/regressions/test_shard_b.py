"""C05 and K06: moving the target decision row must not change citation validity."""
import pytest
from fixtures.synth import build
from glcv import checks, accept

@pytest.mark.parametrize('check',['C05_references','K06_decision_citations'])
@pytest.mark.parametrize('where',['missing','same','other','wrong_id'])
def test_held_decision(check,where):
    if where=='other' and check=='K06_decision_citations':
        # Verifier decision (FLAG-20123): a remote target counts only on ids its own bundle proves
        # (K05). Here the other bundle's header prints the 2024 ECLI and cites the 2019 one only in
        # the body, so the id is unproved there. The proved variant is test_shard_v.py.
        pytest.xfail('remote official id not proved by K05 in its own bundle')
    citing, other = build(), build()
    target = other.rows('decision')[0]
    target.update(decision_id='ee-rk/3-2-1-1-19',tree_id='held-other')
    tree=next(t for t in other.rows('tree') if t['tree_id']==citing.rows('decision')[0]['tree_id'])
    tree.update(tree_id=target['tree_id'],work='w:'+target['decision_id'])
    if where!='wrong_id':
        target['official_ids']=[['ecli','ECLI:EE:RK:2019:3.2.1.1.19']]
    if where=='same':
        citing.rows('decision').append(target)
        citing.rows('tree').append(tree)
    for r in citing.rows('reference')[-2:]:
        r.pop('explanation')
        r.update(resolution='resolved',target_decision=target['decision_id'])
    corpus=accept.corpus_map([other]) if where in ('other','wrong_id') else None
    result=next(x for x in checks.run_all(citing,corpus)[0] if x['check']==check)
    assert 'check raised:' not in str(result)
    if where=='wrong_id' and check=='C05_references':
        # Only K06 must reject the wrong official identifier.
        return
    assert result['ok']==(where in ('same','other'))
