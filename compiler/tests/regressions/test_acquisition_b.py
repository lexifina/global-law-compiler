"""No releasable bundle with absent retrieval evidence or indeterminate licence."""
import pytest
from fixtures.synth import build
from glcv import checks

@pytest.mark.parametrize('table,patch,gate',[
    *[('acquisition', {'licence': x}, 'C01_acquisition') for x in ('   ',' UNKNOWN ',123,'unknown')],
    ('acquisition',dict(retrieved_from='  ',release=None,commit=None),'C01_acquisition'),
    ('source',dict(withdrawn=dict(date='2026-02-30',reason='withdrawal')),'C01_replacement'),
])
def test_release(table,patch,gate):
    b=build()
    b.manifest['releasable']=True
    def result():
        return next(x for x in checks.run_all(b)[0] if x['check']==gate)
    assert result()['ok']
    b.rows(table)[0].update(patch)
    r=result()
    assert not r['ok'] and 'check raised:' not in str(r)

@pytest.mark.parametrize('delta,ok',[
    ({},True),({'on':'2026-02-30','date_basis':'publisher'},False),
    ({'text_retained':1},False),({'observed_at':'yesterday'},False),
    ({'text_retained':False,'reason':'licence'},False),
])
def test_tombstone(delta,ok):
    b=build()
    w=dict(date_basis='first_seen_absent',document='xx-test/1',reason='publisher_removed',
           observed_at='2026-03-01T00:00:00Z',text_retained=True)
    w.update(delta)
    if delta:  # legacy key must not hide errors
        w['date']='2026-03-01'
    b.rows('source')[0]['withdrawn']=w
    r=next(x for x in checks.run_all(b)[0] if x['check']=='C01_replacement')
    assert 'check raised:' not in str(r) and r['ok']==ok
