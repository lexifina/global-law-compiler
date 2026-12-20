"""Regression for FLAG-20108..20112 (court checks false green). Mutates only the synthetic bundle."""
import pytest
from fixtures.synth import build
from glcv import checks


def failures(b):
    return [r['check'] for r in checks.run_all(b)[0] if not r['ok']]


def test_control():
    assert failures(build()) == []


@pytest.mark.parametrize('fault', ['missing_decision','party_cut','parallel_cycle','wrong_target_kind','bad_date','wrong_self','empty_span','unproved_id'])
def test_mutation(fault):
    b=build()
    _,act,jud,parallel=b.rows('reference')
    d=b.rows('decision')[0]
    if fault=='missing_decision':
        b.tables['decision'].clear()
    elif fault=='party_cut':
        p=b.rows('party')[0]
        p.pop('name_raw',None)
        t,s,e=p['name_span']
        raw=checks.Index(b).text_bytes(t)
        p['name_span']=[t,s,next(i for i in range(s+1,e) if raw[i]&192==128)]
    elif fault=='parallel_cycle':
        jud['parallel_of']=parallel['ref_id']
    elif fault=='wrong_target_kind':
        for r in (jud,parallel):
            r.pop('explanation')
            r.update(resolution='resolved',target_instrument=act['target_instrument'])
    elif fault=='bad_date':
        act['static_date']='2025-02-29'
    elif fault=='wrong_self':
        act['target_instrument']='w:ee/teadaanne'
    elif fault=='empty_span':
        act['span'][2]=act['span'][1]
    elif fault=='unproved_id':
        d.update(official_ids=[['ecli','ECLI:EE:RK:2025:99999']],official_ids_from_markup=True)
    assert failures(b),fault
