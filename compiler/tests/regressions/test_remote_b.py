"""A verified tombstone must reach the same work across a bundle boundary."""
import pytest
from fixtures.synth import build
from glcv import checks, accept

@pytest.mark.parametrize('state,valid',[('absent',False),('live',False),('withdrawn',True)])
def test_remote(state,valid):
    src=build()
    remote=build()
    target='w:ee/seadus-1'
    for table in ('tree','rendition','index_act'):
        for row in src.rows(table):
            for field in ('work','instrument_id'):
                if row.get(field)==target:row[field]='w:ee/local'
    assert target not in checks.held_works(checks.Index(src))
    w=dict(date_basis='first_seen_absent',document=target,reason='publisher_removed',
           observed_at='2026-03-01T00:00:00Z',text_retained=True)
    if state=='withdrawn':
        remote.rows('source')[0]['withdrawn']=w
        ix=checks.Index(remote)
        assert checks.c01_replacement(ix)['ok']
        assert target in checks.withdrawn_works(ix)
    src.tables['reference']=src.rows('reference')[:1]
    assert checks.c05_references(checks.Index(src))['ok']
    src.rows('reference')[0].update(target_instrument=target,resolution='withdrawn',explanation='withdrawal')
    corpus=accept.corpus_map([] if state=='absent' else [remote])
    ix=checks.Index(src)
    assert target not in checks.withdrawn_works(ix)
    r=next(x for x in checks.run_all(src,corpus)[0] if x['check']=='C05_references')
    assert 'check raised:' not in str(r) and r['ok']==valid

@pytest.mark.parametrize('conflict', [False,True])
def test_unproved_remote(conflict):
    remote=build()
    target='w:ee/seadus-1'
    w=dict(date_basis='first_seen_absent',document=target,reason='publisher_removed',
           observed_at='2026-03-01T00:00:00Z',text_retained=True)
    remote.rows('source')[0]['withdrawn']=w
    if not conflict:
        w['observed_at']='never'
    assert target not in getattr(accept.corpus_map([remote,build()] if conflict else [remote]),'withdrawn',set())
