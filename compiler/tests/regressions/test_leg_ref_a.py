"""FLAG-10120/10121: C05 legislative reference rows (from glc-tloga test_leg_a.py test_leg_ref)."""
import pytest
@pytest.mark.parametrize('fault',['occurrence','extra_coord','ambiguous_target','blank_reason','time_conflict'])
def test_leg_ref(fault):
    from fixtures.synth import build
    from glcv.checks import run_all
    b=build()
    assert all(r['ok'] for r in run_all(b)[0])
    row=b.rows('reference')[0]
    if fault=='occurrence':
        row.update(resolution='resolved',target_instrument=b.rows('node')[0]['node_key'],explanation=None)
    elif fault=='extra_coord':
        row['span']=list(row['span'])+[9000]
    elif fault=='ambiguous_target':
        row.update(resolution='ambiguous',target_instrument='w:ee/seadus-1',explanation='multiple candidates')
    elif fault=='blank_reason':
        row.update(resolution='not_found',explanation='  ')
    elif fault=='time_conflict':
        row.update(temporal_mode='ambulatory',static_date='2022-02-02')
    assert any(not r['ok'] for r in run_all(b)[0])
